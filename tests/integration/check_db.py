"""Real PostgreSQL and HTTP integration. All write/downgrade tests use a random isolated schema."""
import copy
import json
import socket
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from uuid import uuid4

import sqlalchemy as sa
import uvicorn
from alembic import command
from alembic.config import Config

from app.config import Settings
from app.database import Database
from app.main import create_app
from app.project_contract import inspect_snapshot
from app.project_repository import LOCAL_ORGANIZATION_ID, ProjectRepository
from app.project_tables import definitions, projects, revisions
from electrohome_schema import ProjectSnapshot, snapshot_hash

settings = Settings()
db = Database(settings)
schema = 'mp02b_test_' + uuid4().hex
engine = None
created = False
server = None
thread = None
listener = None


def migrate(target, downgrade=False):
    with engine.connect() as conn:
        config = Config('alembic.ini')
        config.attributes['connection'] = conn
        if downgrade:
            command.downgrade(config, target)
        else:
            command.upgrade(config, target)


def uid():
    return str(uuid4())


def fixture():
    t = {'position_m': {'x': 0, 'y': 0, 'z': 0}, 'rotation_rad': {'x': 0, 'y': 0, 'z': 0}}
    return {'project_id': uid(), 'organization_id': LOCAL_ORGANIZATION_ID, 'name': 'Integration room',
            'schema_version': '1.0.0', 'unit_system': 'SI', 'revision': 1,
            'created_at': '2026-12-01T00:00:00.000000Z', 'updated_at': '2026-12-01T00:00:00.000000Z',
            'buildings': [{'id': uid(), 'name': 'Test building', 'transform': t,
                           'floors': [{'id': uid(), 'name': 'Test floor', 'elevation_m': 0,
                                       'rooms': [{'id': uid(), 'name': 'Test room', 'transform': t,
                                                  'dimensions': {'width_m': 4, 'depth_m': 3, 'height_m': 2.8},
                                                  'walls': []}]}]}],
            'definitions': [{'id': uid(), 'version': 1, 'name': 'Synthetic test load',
                             'kind': 'RESISTIVE_LOAD', 'ratings': {},
                             'provenance': {'source': 'Synthetic integration fixture', 'license': 'Project test',
                                            'verified_status': 'SYNTHETIC_TRAINING_ONLY'},
                             'ports': [{'id': uid(), 'name': 'L', 'role': 'L'}]}],
            'devices': [], 'graph': {'phase': 'SINGLE_PHASE_AC', 'nodes': [], 'cables': [], 'circuits': []}}


def request(path, method='GET', payload=None):
    raw = None if payload is None else json.dumps(payload).encode('utf-8')
    req = Request(base + path, data=raw, method=method, headers={'Content-Type': 'application/json'})
    try:
        with urlopen(req, timeout=20) as response:
            return response.status, json.load(response)
    except HTTPError as exc:
        with exc:
            return exc.code, json.load(exc)


def assert_error(response, status, code):
    assert response[0] == status, response[0]
    assert response[1]['error']['code'] == code, response[1]['error']['code']


try:
    db.check()
    with db.engine.connect() as conn:
        assert conn.execute(sa.text('SELECT current_database()')).scalar_one() == settings.postgres_db
        assert conn.execute(sa.text('SELECT version_num FROM alembic_version')).scalar_one() == '0002_project_revisions'
        conn.execute(sa.text('SELECT key, value FROM platform_metadata LIMIT 1'))
        conn.execute(sa.select(projects.c.id).limit(1))
    assert callable(inspect_snapshot)
    assert ProjectSnapshot.model_json_schema()['properties']['schema_version']['const'] == '1.0.0'
    print('PASS MP02B-DB-01: real PostgreSQL and head migration', flush=True)

    with db.engine.begin() as conn:
        conn.execute(sa.schema.CreateSchema(schema))
    created = True
    engine = sa.create_engine(settings.database_url(), pool_pre_ping=True,
                              connect_args={'connect_timeout': 5, 'options': f'-csearch_path={schema}'})
    migrate('0001_initial')
    with engine.begin() as conn:
        conn.execute(sa.text("INSERT INTO platform_metadata (key,value) VALUES ('mp02b_test','preserved')"))
    migrate('head')
    with engine.connect() as conn:
        assert conn.execute(sa.text('SELECT value FROM platform_metadata')).scalar_one() == 'preserved'
    print('PASS MP02B-DB-02: upgrade from 0001 preserves metadata', flush=True)

    # A separate real ASGI server uses only the isolated test schema.
    isolated = Database(settings)
    isolated.__dict__['engine'] = engine
    listener = socket.socket()
    listener.bind(('127.0.0.1', 0))
    base = f'http://127.0.0.1:{listener.getsockname()[1]}'
    server = uvicorn.Server(uvicorn.Config(create_app(settings, database=isolated), log_level='warning',
                                          access_log=False))
    thread = threading.Thread(target=server.run, kwargs={'sockets': [listener]}, daemon=True)
    thread.start()
    for _ in range(100):
        if server.started:
            break
        if not thread.is_alive():
            raise RuntimeError('Isolated API stopped')
        time.sleep(.1)
    assert server.started
    assert request('/ready')[0] == 200

    path = '/api/v1/projects'
    payload = fixture()
    status, first = request(path, 'POST', payload)
    assert status == 201, status
    pid = payload['project_id']
    route = path + '/' + pid
    assert first['snapshot']['revision'] == 1
    assert first['snapshot_hash'] == snapshot_hash(ProjectSnapshot.model_validate(first['snapshot']))
    assert first['solver_status'] == 'NOT_IMPLEMENTED'
    assert request(route) == (200, first)
    assert_error(request(path, 'POST', payload), 409, 'PROJECT_ALREADY_EXISTS')
    print('PASS MP02B-DB-03: actual HTTP create/read/hash and duplicate create', flush=True)

    updated = copy.deepcopy(first['snapshot'])
    updated['name'] = 'Updated integration room'
    status, second = request(route, 'PATCH', updated)
    assert status == 200 and second['snapshot']['revision'] == 2
    assert second['snapshot']['created_at'] == first['snapshot']['created_at']
    assert second['snapshot_hash'] != first['snapshot_hash']
    assert request(route + '/revisions/1') == (200, first)
    assert_error(request(route, 'PATCH', updated), 409, 'STALE_REVISION')
    assert request(route + '/revisions')[1]['revisions'][0]['revision'] == 2
    print('PASS MP02B-DB-04: immutable history and stale conflict', flush=True)

    # Conflicting definition content (even after removal/reintroduction) must roll back.
    conflicting = copy.deepcopy(second['snapshot'])
    conflicting['definitions'][0]['name'] = 'Mutated same version'
    new_definition = copy.deepcopy(conflicting['definitions'][0])
    new_definition['id'] = '00000000-0000-0000-0000-000000000001'
    conflicting['definitions'].append(new_definition)
    assert_error(request(route, 'PATCH', conflicting), 409, 'DEFINITION_VERSION_CONFLICT')
    assert request(route) == (200, second)
    with engine.connect() as conn:
        assert conn.execute(sa.select(sa.func.count()).select_from(definitions)).scalar_one() == 1
        assert conn.execute(sa.select(sa.func.count()).select_from(revisions)).scalar_one() == 2
    bad = copy.deepcopy(second['snapshot'])
    bad['name'] = 'Invalid\x00name'
    assert_error(request(route, 'PATCH', bad), 422, 'INVALID_UNICODE_NUL')
    assert request(route) == (200, second)
    print('PASS MP02B-DB-05: invalid update and definition registry conflict rollback', flush=True)

    barrier = threading.Barrier(2)
    def writer(label):
        change = copy.deepcopy(second['snapshot'])
        change['name'] = label
        barrier.wait(timeout=10)
        return request(route, 'PATCH', change)
    with ThreadPoolExecutor(max_workers=2) as pool:
        a = pool.submit(writer, 'Concurrent A')
        b = pool.submit(writer, 'Concurrent B')
        results = [a.result(), b.result()]
    assert sorted(r[0] for r in results) == [200, 409]
    loser = next(r for r in results if r[0] == 409)
    assert_error(loser, 409, 'STALE_REVISION')
    latest = next(r[1] for r in results if r[0] == 200)
    assert latest['snapshot']['revision'] == 3
    engine.dispose()  # no open requests; force fresh connection on next read
    assert request(route) == (200, latest)
    assert ProjectRepository(engine).get(pid).revision == 3
    assert request(route + '/revisions/1') == (200, first)
    assert_error(request(route + '/revisions/99'), 404, 'PROJECT_OR_REVISION_NOT_FOUND')
    print('PASS MP02B-DB-06: concurrent writers, reconnect and history', flush=True)

    # Definition identity is local-catalogue-wide, not just within a project.
    other = fixture()
    other['definitions'] = copy.deepcopy(payload['definitions'])
    other['definitions'][0]['name'] = 'Conflicting cross-project definition'
    assert_error(request(path, 'POST', other), 409, 'DEFINITION_VERSION_CONFLICT')
    assert_error(request(path + '/' + other['project_id']), 404, 'PROJECT_OR_REVISION_NOT_FOUND')
    other['definitions'][0]['version'] = 2
    assert request(path, 'POST', other)[0] == 201
    removed = copy.deepcopy(latest['snapshot'])
    removed['definitions'] = []
    status, fourth = request(route, 'PATCH', removed)
    assert status == 200 and fourth['snapshot']['revision'] == 4
    reintroduced = copy.deepcopy(fourth['snapshot'])
    reintroduced['definitions'] = copy.deepcopy(payload['definitions'])
    reintroduced['definitions'][0]['name'] = 'Changed after removal'
    assert_error(request(route, 'PATCH', reintroduced), 409, 'DEFINITION_VERSION_CONFLICT')
    assert request(route) == (200, fourth)
    print('PASS MP02B-DB-08: cross-project version conflict, new version and reintroduction', flush=True)

    server.should_exit = True
    thread.join(15)
    assert not thread.is_alive()
    migrate('0001_initial', downgrade=True)
    with engine.connect() as conn:
        assert not sa.inspect(conn).has_table('projects', schema=schema)
        assert conn.execute(sa.text('SELECT value FROM platform_metadata')).scalar_one() == 'preserved'
    migrate('head')
    with engine.connect() as conn:
        assert conn.execute(sa.select(sa.func.count()).select_from(projects)).scalar_one() == 0
    print('PASS MP02B-DB-07: downgrade/upgrade only in isolated schema', flush=True)
finally:
    if server is not None:
        server.should_exit = True
    if thread is not None:
        thread.join(15)
    if listener is not None:
        listener.close()
    if engine is not None:
        engine.dispose()
    if created and (thread is None or not thread.is_alive()):
        with db.engine.begin() as conn:
            conn.execute(sa.schema.DropSchema(schema, cascade=True))
    db.close()

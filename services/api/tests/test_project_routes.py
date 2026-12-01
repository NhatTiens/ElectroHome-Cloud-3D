"""MP02B HTTP contract tests. No fake PostgreSQL success; real DB tests are separate."""
import copy
import json
from pathlib import Path
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config import Settings
from app.main import create_app
from app.project_repository import ProjectError, definition_hash, validate_local
from electrohome_schema import ProjectSnapshot, canonical_bytes
from electrohome_schema.models import MAX_SNAPSHOT_BYTES, parse_snapshot

FIXTURE = Path(__file__).resolve().parents[3] / 'tests/reference/fixtures/one-room-v1.json'
BASE = '/api/v1/projects'


def data():
    return json.loads(FIXTURE.read_text(encoding='utf-8'))


@pytest.fixture
def client():
    with TestClient(create_app(Settings(postgres_password=None))) as c:
        yield c


def test_validate_no_database(client):
    response = client.post(BASE + '/validate', json=data())
    assert response.status_code == 200
    result = response.json()
    assert result['snapshot']['revision'] == 1
    assert result['solver_status'] == 'NOT_IMPLEMENTED'
    assert len(result['snapshot_hash']) == 64
    UUID(response.headers['X-Request-ID'])


def test_create_cannot_fake_success_without_database(client):
    r = client.post(BASE, json=data())
    assert r.status_code == 503
    assert r.json()['error']['code'] == 'DATABASE_UNAVAILABLE'


def test_read_cannot_fake_success_without_database(client):
    r = client.get(BASE + '/' + data()['project_id'])
    assert r.status_code == 503


def test_openapi_body_and_routes(client):
    spec = client.get('/openapi.json').json()
    assert 'ProjectSnapshot' in spec['components']['schemas']
    paths = spec['paths']
    for path, method in [(BASE, 'post'), (BASE + '/validate', 'post'),
                         (BASE + '/{project_id}', 'patch')]:
        body = paths[path][method]['requestBody']['content']['application/json']['schema']
        assert body['$ref'] == '#/components/schemas/ProjectSnapshot'
    assert BASE + '/{project_id}/revisions/{revision}' in paths
    assert BASE + '/{project_id}/revisions' in paths


@pytest.mark.parametrize('raw,status,code', [
    (b'{"a":1,"a":2}', 422, 'DUPLICATE_JSON_KEY'),
    (b'{"a":NaN}', 422, 'NONFINITE_NUMBER'),
    (b'{', 422, 'INVALID_JSON'),
    (b'{}', 422, 'INVALID_SNAPSHOT'),
    (b'x' * (MAX_SNAPSHOT_BYTES + 1), 413, 'PAYLOAD_TOO_LARGE'),
], ids=['duplicate-key', 'nonfinite-number', 'invalid-json', 'invalid-snapshot', 'oversized-payload'])
def test_bad_payload(client, raw, status, code):
    r = client.post(BASE, content=raw, headers={'Content-Type': 'application/json'})
    assert r.status_code == status
    assert r.json()['error']['code'] == code
    assert r.json()['error']['request_id'] == r.headers['X-Request-ID']


def test_wrong_media_type(client):
    assert client.post(BASE, content='{}').status_code == 415


def test_nul_prevents_jsonb_write(client):
    payload = data()
    payload['name'] = 'bad\x00name'
    r = client.post(BASE, json=payload)
    assert r.status_code == 422
    assert r.json()['error']['code'] == 'INVALID_UNICODE_NUL'
    with pytest.raises(ValueError, match='INVALID_UNICODE_NUL'):
        canonical_bytes(ProjectSnapshot.model_validate(payload))


def test_invalid_surrogate_rejected(client):
    payload = data()
    payload['name'] = 'bad\ud800name'
    r = client.post(BASE, content=json.dumps(payload), headers={'Content-Type': 'application/json'})
    assert r.status_code == 422
    assert r.json()['error']['code'] == 'INVALID_UNICODE'


def test_other_organization_rejected(client):
    payload = data()
    payload['organization_id'] = str(UUID(int=9899))
    r = client.post(BASE, json=payload)
    assert r.status_code == 422
    assert r.json()['error']['code'] == 'LOCAL_ORGANIZATION_REQUIRED'


def test_self_review_rejected(client):
    payload = data()
    payload['definitions'][0]['provenance'].update(
        verified_status='REVIEWED', reviewer='Unverified claim', datasheet='Unverified claim')
    r = client.post(BASE, json=payload)
    assert r.status_code == 422
    assert r.json()['error']['code'] == 'REVIEW_NOT_AUTHORIZED'
    with pytest.raises(ProjectError, match='REVIEW_NOT_AUTHORIZED'):
        validate_local(ProjectSnapshot.model_validate(payload))


def test_invalid_uuid_path(client):
    assert client.get(BASE + '/not-a-uuid').status_code == 422


def test_definition_fingerprint():
    a = parse_snapshot(FIXTURE.read_bytes()).definitions[0]
    b = copy.deepcopy(a.model_dump())
    b['name'] = 'Different training definition'
    changed = type(a).model_validate(b)
    assert definition_hash(a) != definition_hash(changed)
    assert definition_hash(a) == definition_hash(type(a).model_validate(a.model_dump()))
    b['version'] = '2'
    with pytest.raises(ValidationError):
        type(a).model_validate(b)

"""MP02-02/03/04 unit fixtures: never represent real equipment or solver results."""
import json
from pathlib import Path
from uuid import UUID

import pytest
from pydantic import ValidationError

from app.project_contract import inspect_snapshot
from electrohome_graph import validate_graph
from electrohome_schema import ProjectSnapshot, canonical_bytes, snapshot_hash
from electrohome_schema.export import artifacts
from electrohome_schema.models import MAX_SNAPSHOT_BYTES, parse_snapshot

ROOT = Path(__file__).resolve().parents[3]
FIXTURE = ROOT / 'tests/reference/fixtures/one-room-v1.json'


def fixture():
    return json.loads(FIXTURE.read_text(encoding='utf-8'))


def test_mp02_schema_roundtrip():
    model = parse_snapshot(FIXTURE.read_bytes())
    restored = parse_snapshot(canonical_bytes(model))
    assert restored == model
    assert restored.buildings[0].floors[0].rooms[0].dimensions.width_m == 4
    assert snapshot_hash(model) == snapshot_hash(restored)


def test_mp02_hash_canonical():
    data = fixture()
    a = ProjectSnapshot.model_validate(data)
    b = parse_snapshot(json.dumps(data, sort_keys=True).encode())
    assert snapshot_hash(a) == snapshot_hash(b)
    data['name'] = 'Changed'
    assert snapshot_hash(a) != snapshot_hash(ProjectSnapshot.model_validate(data))


def test_mp02_hash_negative_zero():
    data = fixture()
    a = ProjectSnapshot.model_validate(data)
    data['buildings'][0]['transform']['position_m']['x'] = -0.0
    assert snapshot_hash(a) == snapshot_hash(ProjectSnapshot.model_validate(data))


@pytest.mark.parametrize('field,value', [('schema_version', '2.0.0'), ('unit_system', 'cm'),
                                        ('revision', '1'), ('revision', True), ('name', ''),
                                        ('created_at', '2026-02-30T00:00:00.000000Z')])
def test_mp02_invalid_field(field, value):
    data = fixture()
    data[field] = value
    with pytest.raises(ValidationError):
        ProjectSnapshot.model_validate(data)


@pytest.mark.parametrize('value', [float('inf'), float('nan'), -1, 0, '4', True])
def test_mp02_invalid_geometry(value):
    data = fixture()
    data['buildings'][0]['floors'][0]['rooms'][0]['dimensions']['width_m'] = value
    with pytest.raises(ValidationError):
        ProjectSnapshot.model_validate(data)


def test_mp02_negative_coordinate():
    data = fixture()
    data['buildings'][0]['transform']['position_m']['x'] = -2
    assert ProjectSnapshot.model_validate(data).buildings[0].transform.position_m.x == -2


def test_mp02_unknown_field():
    data = fixture()
    data['devices'][0]['parameters']['voltage'] = 100
    with pytest.raises(ValidationError, match='Extra inputs'):
        ProjectSnapshot.model_validate(data)


def test_mp02_duplicate_id():
    data = fixture()
    data['devices'][1]['id'] = data['devices'][0]['id']
    with pytest.raises(ValidationError, match='DUPLICATE_ID'):
        ProjectSnapshot.model_validate(data)


@pytest.mark.parametrize('field,code', [('room_id', 'UNKNOWN_ROOM_REFERENCE'),
                                      ('definition_id', 'UNKNOWN_DEFINITION_VERSION')])
def test_mp02_bad_reference(field, code):
    data = fixture()
    data['devices'][0][field] = str(UUID(int=999))
    with pytest.raises(ValidationError, match=code):
        ProjectSnapshot.model_validate(data)


def test_mp02_unknown_node():
    data = fixture()
    data['devices'][0]['terminals'][0]['node_id'] = str(UUID(int=999))
    with pytest.raises(ValidationError, match='UNKNOWN_NODE_REFERENCE'):
        ProjectSnapshot.model_validate(data)


def test_mp02_unknown_port():
    data = fixture()
    data['devices'][0]['terminals'][0]['port_id'] = str(UUID(int=999))
    with pytest.raises(ValidationError, match='UNKNOWN_PORT_REFERENCE'):
        ProjectSnapshot.model_validate(data)


def test_mp02_review_evidence_required():
    data = fixture()
    data['definitions'][0]['provenance']['verified_status'] = 'REVIEWED'
    with pytest.raises(ValidationError, match='REVIEW_EVIDENCE_REQUIRED'):
        ProjectSnapshot.model_validate(data)


def test_mp02_missing_electrical_input_is_unknown():
    data = fixture()
    data['devices'][0]['parameters']['voltage_v_rms'] = None
    data['graph']['cables'][0]['resistance_ohm'] = None
    model = ProjectSnapshot.model_validate(data)
    assert model.devices[0].parameters.voltage_v_rms is None
    diagnostics = validate_graph(model)
    assert {d.code for d in diagnostics} >= {'UNKNOWN_PARAMETERS', 'UNKNOWN_CABLE_RESISTANCE'}
    assert any(d.missing_inputs == ('voltage_v_rms',) for d in diagnostics)


def test_mp02_open_switch_not_structural_error():
    model = parse_snapshot(FIXTURE.read_bytes())
    assert model.devices[2].state == 'OPEN'
    assert validate_graph(model) == ()
    assert inspect_snapshot(FIXTURE.read_bytes())['solver_status'] == 'NOT_IMPLEMENTED'


def test_mp02_roles_and_missing_terminals():
    data = fixture()
    data['graph']['nodes'][0]['role'] = 'PE'
    data['devices'][1]['terminals'].pop()
    data['devices'][2]['terminals'][0]['node_id'] = None
    diagnostics = validate_graph(ProjectSnapshot.model_validate(data))
    codes = {d.code for d in diagnostics}
    assert {'INCOMPATIBLE_CABLE_ROLE', 'INCOMPATIBLE_TERMINAL_ROLE', 'MISSING_TERMINALS',
            'DANGLING_TERMINAL'} <= codes
    assert diagnostics == tuple(sorted(diagnostics))


def test_mp02_unsupported_phase_and_island():
    data = fixture()
    data['graph']['phase'] = 'THREE_PHASE_AC'
    data['graph']['nodes'].append({'id': str(UUID(int=999)), 'role': 'N'})
    codes = {d.code for d in validate_graph(ProjectSnapshot.model_validate(data))}
    assert {'UNSUPPORTED_PHASE', 'ISOLATED_NODE'} <= codes


def test_mp02_parallel_edges_and_order():
    data = fixture()
    cable = dict(data['graph']['cables'][0], id=str(UUID(int=999)))
    data['graph']['cables'].append(cable)
    first = validate_graph(ProjectSnapshot.model_validate(data))
    data['graph']['cables'].reverse()
    second = validate_graph(ProjectSnapshot.model_validate(data))
    assert first == second
    assert len([d for d in first if d.code == 'PARALLEL_CABLE_REVIEW']) == 2


def test_mp02_parser_limits_and_duplicate_keys():
    with pytest.raises(ValueError, match='PAYLOAD_TOO_LARGE'):
        parse_snapshot(b' ' * (MAX_SNAPSHOT_BYTES + 1))
    with pytest.raises(ValueError, match='DUPLICATE_JSON_KEY'):
        parse_snapshot(b'{"x": 1, "x": 2}')
    with pytest.raises(ValueError, match='NONFINITE_NUMBER'):
        parse_snapshot(b'{"x": NaN}')


def test_mp02_contract_artifacts_match():
    schema, ts = artifacts()
    assert (ROOT / 'packages/project-schema/project-v1.schema.json').read_text(encoding='utf-8') == schema
    assert (ROOT / 'apps/web/src/contracts/project-v1.ts').read_text(encoding='utf-8') == ts


def test_mp02_unicode_and_nesting():
    data = fixture()
    data['name'] = '\ud800'
    with pytest.raises((ValueError, UnicodeError)):
        parse_snapshot(json.dumps(data).encode())
    with pytest.raises(ValueError, match='JSON_NESTING_LIMIT'):
        parse_snapshot(b'[' * 10000 + b']' * 10000)


def test_mp02_no_source_and_multiple_sources():
    data = fixture()
    data['devices'].pop(0)
    assert 'NO_SOURCE' in {d.code for d in validate_graph(ProjectSnapshot.model_validate(data))}
    data = fixture()
    source = json.loads(json.dumps(data['devices'][0]))
    source['id'] = str(UUID(int=900))
    for i, terminal in enumerate(source['terminals']):
        terminal['id'] = str(UUID(int=901 + i))
    data['devices'].append(source)
    assert 'MULTIPLE_SOURCES' in {d.code for d in validate_graph(ProjectSnapshot.model_validate(data))}


def test_mp02_duplicate_definition_version():
    data = fixture()
    data['definitions'].append(data['definitions'][0])
    with pytest.raises(ValidationError, match='DUPLICATE_DEFINITION_VERSION'):
        ProjectSnapshot.model_validate(data)


def test_mp02_mutated_list_revalidated_before_hash():
    model = parse_snapshot(FIXTURE.read_bytes())
    model.devices.append(model.devices[0])
    with pytest.raises(ValidationError, match='DUPLICATE_ID'):
        snapshot_hash(model)

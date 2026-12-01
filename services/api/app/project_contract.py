"""Transport-neutral adapter for future project API. Does not persist or solve."""
from dataclasses import asdict

from electrohome_graph import validate_graph
from electrohome_schema import snapshot_hash
from electrohome_schema.models import parse_snapshot


def inspect_snapshot(raw: bytes) -> dict:
    snapshot = parse_snapshot(raw)
    return {
        'schema_version': snapshot.schema_version,
        'project_id': snapshot.project_id,
        'revision': snapshot.revision,
        'snapshot_hash': snapshot_hash(snapshot),
        'diagnostics': [asdict(item) for item in validate_graph(snapshot)],
        'solver_status': 'NOT_IMPLEMENTED',
    }

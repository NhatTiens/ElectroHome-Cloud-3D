"""Atomic local-development persistence; no authentication or electrical solver."""
import hashlib
import json
from datetime import datetime, timezone

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import insert

from electrohome_schema import ProjectSnapshot, canonical_bytes, snapshot_hash
from app.project_tables import definitions, projects, revisions

# Single local development context, NOT evidence of tenant authorization.
LOCAL_ORGANIZATION_ID = '00000000-0000-0000-0000-000000000002'


class ProjectError(Exception):
    def __init__(self, code: str, status: int):
        self.code = code
        self.status = status
        super().__init__(code)


def timestamp():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')


def validate_local(snapshot: ProjectSnapshot):
    canonical_bytes(snapshot)
    if snapshot.organization_id != LOCAL_ORGANIZATION_ID:
        raise ProjectError('LOCAL_ORGANIZATION_REQUIRED', 422)
    if any(d.provenance.verified_status == 'REVIEWED' for d in snapshot.definitions):
        raise ProjectError('REVIEW_NOT_AUTHORIZED', 422)


def definition_hash(definition):
    def normalize(value):
        if isinstance(value, float) and value == 0:
            return 0.0
        if isinstance(value, list):
            return [normalize(v) for v in value]
        if isinstance(value, dict):
            return {k: normalize(v) for k, v in value.items()}
        return value
    data = json.dumps(normalize(definition.model_dump(mode='json')), sort_keys=True,
                      separators=(',', ':'), ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(data.encode('utf-8')).hexdigest()


class ProjectRepository:
    def __init__(self, engine):
        self.engine = engine

    def _register(self, connection, snapshot):
        # Stable lock acquisition order across concurrent writers of different projects.
        for d in sorted(snapshot.definitions, key=lambda d: (d.id, d.version)):
            digest = definition_hash(d)
            connection.execute(insert(definitions).values(
                definition_id=d.id, version=d.version, content_hash=digest,
            ).on_conflict_do_nothing(index_elements=['definition_id', 'version']))
            existing = connection.execute(sa.select(definitions.c.content_hash).where(
                definitions.c.definition_id == d.id, definitions.c.version == d.version,
            )).scalar_one()
            if existing != digest:
                raise ProjectError('DEFINITION_VERSION_CONFLICT', 409)

    def _append(self, connection, snapshot):
        try:
            digest = snapshot_hash(snapshot)
        except ValueError as exc:
            if str(exc) == "PAYLOAD_TOO_LARGE":
                raise ProjectError("PAYLOAD_TOO_LARGE", 413) from exc
            raise
        self._register(connection, snapshot)
        connection.execute(revisions.insert().values(
            project_id=snapshot.project_id, revision=snapshot.revision,
            schema_version=snapshot.schema_version, snapshot=snapshot.model_dump(mode='json'),
            snapshot_hash=digest,
            created_at=datetime.fromisoformat(snapshot.updated_at.replace('Z', '+00:00')),
        ))

    def _read(self, connection, project_id, revision=None):
        stmt = sa.select(revisions).join(projects, projects.c.id == revisions.c.project_id).where(
            projects.c.id == project_id, projects.c.organization_id == LOCAL_ORGANIZATION_ID,
            revisions.c.revision == (projects.c.current_revision if revision is None else revision),
        )
        row = connection.execute(stmt).mappings().one_or_none()
        if row is None:
            raise ProjectError('PROJECT_OR_REVISION_NOT_FOUND', 404)
        snapshot = ProjectSnapshot.model_validate(row['snapshot'])
        if (snapshot_hash(snapshot) != row['snapshot_hash'] or snapshot.revision != row['revision']
                or snapshot.project_id != project_id or snapshot.schema_version != row['schema_version']
                or snapshot.organization_id != LOCAL_ORGANIZATION_ID):
            raise ProjectError('STORED_SNAPSHOT_INTEGRITY_ERROR', 500)
        return snapshot

    def create(self, snapshot):
        validate_local(snapshot)
        if snapshot.revision != 1:
            raise ProjectError('INITIAL_REVISION_REQUIRED', 422)
        now = timestamp()
        saved = ProjectSnapshot.model_validate({**snapshot.model_dump(), 'created_at': now, 'updated_at': now})
        with self.engine.begin() as connection:
            inserted = connection.execute(insert(projects).values(
                id=saved.project_id, organization_id=LOCAL_ORGANIZATION_ID, current_revision=1,
            ).on_conflict_do_nothing(index_elements=['id']).returning(projects.c.id)).scalar_one_or_none()
            if inserted is None:
                raise ProjectError('PROJECT_ALREADY_EXISTS', 409)
            self._append(connection, saved)
        return saved

    def get(self, project_id, revision=None):
        with self.engine.connect() as connection:
            return self._read(connection, project_id, revision)

    def update(self, project_id, snapshot):
        validate_local(snapshot)
        if project_id != snapshot.project_id:
            raise ProjectError('PROJECT_ID_MISMATCH', 422)
        with self.engine.begin() as connection:
            current = self._read(connection, project_id)
            if current.revision != snapshot.revision:
                raise ProjectError('STALE_REVISION', 409)
            if current.revision == 2147483647:
                raise ProjectError('REVISION_LIMIT', 409)
            # CAS UPDATE serializes same-project writers; a loser inserts nothing.
            result = connection.execute(projects.update().where(
                projects.c.id == project_id, projects.c.organization_id == LOCAL_ORGANIZATION_ID,
                projects.c.current_revision == snapshot.revision,
            ).values(current_revision=snapshot.revision + 1))
            if result.rowcount != 1:
                raise ProjectError('STALE_REVISION', 409)
            saved = ProjectSnapshot.model_validate({**snapshot.model_dump(),
                'revision': current.revision + 1, 'created_at': current.created_at,
                'updated_at': max(timestamp(), current.updated_at)})
            self._append(connection, saved)
        return saved

    def history(self, project_id):
        with self.engine.connect() as connection:
            self._read(connection, project_id)
            return [dict(row) for row in connection.execute(sa.select(
                revisions.c.revision, revisions.c.schema_version, revisions.c.snapshot_hash,
                revisions.c.created_at,
            ).where(revisions.c.project_id == project_id).order_by(revisions.c.revision.desc()).limit(100)).mappings()]

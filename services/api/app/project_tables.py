"""PostgreSQL storage contract; revision rows are append-only via the repository."""
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB

metadata = sa.MetaData()
projects = sa.Table(
    'projects', metadata,
    sa.Column('id', sa.String(36), primary_key=True),
    sa.Column('organization_id', sa.String(36), nullable=False),
    sa.Column('current_revision', sa.Integer, nullable=False),
    sa.CheckConstraint('current_revision >= 1', name='ck_project_revision_positive'),
)
revisions = sa.Table(
    'project_revisions', metadata,
    sa.Column('project_id', sa.String(36), sa.ForeignKey('projects.id'), primary_key=True),
    sa.Column('revision', sa.Integer, primary_key=True),
    sa.Column('schema_version', sa.String(20), nullable=False),
    sa.Column('snapshot', JSONB, nullable=False),
    sa.Column('snapshot_hash', sa.String(64), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint('revision >= 1', name='ck_revision_positive'),
)
definitions = sa.Table(
    'device_definition_versions', metadata,
    sa.Column('definition_id', sa.String(36), primary_key=True),
    sa.Column('version', sa.Integer, primary_key=True),
    sa.Column('content_hash', sa.String(64), nullable=False),
    sa.CheckConstraint('version >= 1', name='ck_definition_version_positive'),
)
# Deferred FK permits insertion of the project and initial revision in one transaction.
projects.append_constraint(sa.ForeignKeyConstraint(
    ['id', 'current_revision'], ['project_revisions.project_id', 'project_revisions.revision'],
    name='fk_project_current_revision', deferrable=True, initially='DEFERRED',
    use_alter=True,
))

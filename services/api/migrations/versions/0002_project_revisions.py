"""Versioned local project storage. Preserve 0001 and existing metadata."""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB

revision = '0002_project_revisions'
down_revision = '0001_initial'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('projects',
                    sa.Column('id', sa.String(36), primary_key=True),
                    sa.Column('organization_id', sa.String(36), nullable=False),
                    sa.Column('current_revision', sa.Integer, nullable=False),
                    sa.CheckConstraint('current_revision >= 1', name='ck_project_revision_positive'))
    op.create_table('project_revisions',
                    sa.Column('project_id', sa.String(36), sa.ForeignKey('projects.id'), primary_key=True),
                    sa.Column('revision', sa.Integer, primary_key=True),
                    sa.Column('schema_version', sa.String(20), nullable=False),
                    sa.Column('snapshot', JSONB, nullable=False),
                    sa.Column('snapshot_hash', sa.String(64), nullable=False),
                    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
                    sa.CheckConstraint('revision >= 1', name='ck_revision_positive'))
    op.create_foreign_key('fk_project_current_revision', 'projects', 'project_revisions',
                          ['id', 'current_revision'], ['project_id', 'revision'],
                          deferrable=True, initially='DEFERRED')
    op.create_table('device_definition_versions',
                    sa.Column('definition_id', sa.String(36), primary_key=True),
                    sa.Column('version', sa.Integer, primary_key=True),
                    sa.Column('content_hash', sa.String(64), nullable=False),
                    sa.CheckConstraint('version >= 1', name='ck_definition_version_positive'))


def downgrade():
    op.drop_constraint('fk_project_current_revision', 'projects', type_='foreignkey')
    op.drop_table('device_definition_versions')
    op.drop_table('project_revisions')
    op.drop_table('projects')

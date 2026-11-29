"""Initialize platform metadata; no business schema yet."""
from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table("platform_metadata", sa.Column("key", sa.String(100), primary_key=True),
                    sa.Column("value", sa.Text(), nullable=False))


def downgrade():
    op.drop_table("platform_metadata")

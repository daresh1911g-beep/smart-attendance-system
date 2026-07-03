"""
${message}
"""

from alembic import op
import sqlalchemy as sa

revision = '${up_revision}'
down_revision = ${down_revision!r}
branch_labels = ${branch_labels!r}
depends_on = ${depends_on!r}


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass

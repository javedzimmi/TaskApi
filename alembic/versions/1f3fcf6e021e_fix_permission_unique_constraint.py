"""fix permission unique constraint

Revision ID: 1f3fcf6e021e
Revises: 414f55830fee
Create Date: 2026-01-31 17:51:09.247920

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1f3fcf6e021e'
down_revision: Union[str, Sequence[str], None] = '414f55830fee'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

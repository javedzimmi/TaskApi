"""add company_id to role_permission

Revision ID: ae28b3a67d15
Revises: 2298581d4424
Create Date: 2026-01-31 23:17:27.413148

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ae28b3a67d15'
down_revision: Union[str, Sequence[str], None] = '2298581d4424'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

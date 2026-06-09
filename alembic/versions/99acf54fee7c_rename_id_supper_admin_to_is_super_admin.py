"""rename id_supper_admin to is_super_admin

Revision ID: 99acf54fee7c
Revises: 58701e180445
Create Date: 2026-01-31 22:58:20.438551

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '99acf54fee7c'
down_revision: Union[str, Sequence[str], None] = '58701e180445'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

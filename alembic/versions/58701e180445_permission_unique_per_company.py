"""permission unique per company

Revision ID: 58701e180445
Revises: 7c14d7279801
Create Date: 2026-01-31 22:52:04.583738

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '58701e180445'
down_revision: Union[str, Sequence[str], None] = '7c14d7279801'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

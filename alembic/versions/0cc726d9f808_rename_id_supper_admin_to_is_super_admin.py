"""rename id_supper_admin to is_super_admin

Revision ID: 0cc726d9f808
Revises: 8cf2873add2f
Create Date: 2026-01-31 15:53:26.963230

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0cc726d9f808'
down_revision: Union[str, Sequence[str], None] = '8cf2873add2f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

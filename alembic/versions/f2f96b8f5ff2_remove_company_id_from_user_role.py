"""remove company_id from user_role

Revision ID: f2f96b8f5ff2
Revises: e1005f25dd6f
Create Date: 2026-02-01 16:07:03.858295
"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


revision: str = 'f2f96b8f5ff2'
down_revision: Union[str, Sequence[str], None] = 'e1005f25dd6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    # ✅ 1. DROP FOREIGN KEY (EXACT NAME FROM ERROR)
    op.drop_constraint(
        "FK__user-role__compa__607251E5",
        "user-role",
        type_="foreignkey"
    )

    # ✅ 2. DROP COLUMN
    op.drop_column("user-role", "company_id")


def downgrade() -> None:
    """Downgrade schema."""

    # 🔙 1. ADD COLUMN BACK
    op.add_column(
        "user-role",
        sa.Column("company_id", sa.Integer(), nullable=True)
    )

    # 🔙 2. ADD FK BACK (name can be custom)
    op.create_foreign_key(
        "fk_user_role_company_id",
        "user-role",
        "user",
        ["company_id"],
        ["id"]
    )

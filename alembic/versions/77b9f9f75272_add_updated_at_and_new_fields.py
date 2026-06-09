"""add updated_at and new fields

Revision ID: 77b9f9f75272
Revises: f2f96b8f5ff2
Create Date: 2026-02-02 16:29:57.140327
"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


# --- REQUIRED BY ALEMBIC (DO NOT REMOVE) ---
revision = "77b9f9f75272"
down_revision = "f2f96b8f5ff2"
branch_labels = None
depends_on = None
# ------------------------------------------


def upgrade():
    # column already exists in DB
    # so just mark migration as applied
    pass


def downgrade():
    pass

from alembic import op
import sqlalchemy as sa

revision = '2298581d4424'
down_revision = '99acf54fee7c'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "role_permission",
        sa.Column(
            "company_id",
            sa.Integer(),
            sa.ForeignKey("user.id"),
            nullable=True
        )
    )


def downgrade():
    op.drop_column("role_permission", "company_id")

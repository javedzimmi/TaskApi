from alembic import op
import sqlalchemy as sa

revision = "abcd1234"
down_revision = "426e5520f440"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "designations",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("company_id", sa.Integer, sa.ForeignKey("dbo.user.id")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True)),
        sa.Column("created_by", sa.Integer, sa.ForeignKey("dbo.user.id")),
        sa.Column("updated_by", sa.Integer, sa.ForeignKey("dbo.user.id")),
        schema="dbo"
    )


def downgrade():
    op.execute("""
    IF OBJECT_ID('dbo.designations', 'U') IS NOT NULL
        DROP TABLE dbo.designations
    """)

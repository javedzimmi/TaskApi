from alembic import op
import sqlalchemy as sa

revision = '414f55830fee'
down_revision = '0cc726d9f808'
branch_labels = None
depends_on = None


def upgrade():
    # 1️⃣ Add new column as NULLABLE
    op.add_column(
        "user",
        sa.Column(
            "is_super_admin",
            sa.Boolean(),
            nullable=True
        )
    )

    # 2️⃣ Copy data safely (NULL → 0)
    op.execute("""
        UPDATE [user]
        SET is_super_admin = ISNULL(id_supper_admin, 0)
    """)

    # 3️⃣ ALTER column → NOT NULL (TYPE REQUIRED for MSSQL)
    op.alter_column(
        "user",
        "is_super_admin",
        existing_type=sa.Boolean(),   # 🔥 THIS IS THE FIX
        nullable=False
    )

    # 4️⃣ Drop old column
    op.drop_column("user", "id_supper_admin")


def downgrade():
    op.add_column(
        "user",
        sa.Column(
            "id_supper_admin",
            sa.Boolean(),
            nullable=True
        )
    )

    op.execute("""
        UPDATE [user]
        SET id_supper_admin = is_super_admin
    """)

    op.alter_column(
        "user",
        "id_supper_admin",
        existing_type=sa.Boolean(),   # 🔥 REQUIRED HERE TOO
        nullable=False
    )

    op.drop_column("user", "is_super_admin")

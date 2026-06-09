from alembic import op
import sqlalchemy as sa

revision = '7c14d7279801'
down_revision = '1f3fcf6e021e'
branch_labels = None
depends_on = None


def upgrade():
    # 🔥 1. OLD UNIQUE constraint DROP (name)
    op.drop_constraint(
        "UQ__permissi__72E12F1B4A62892D",  # exact name from error
        "permissions",
        type_="unique"
    )

    # 🔥 2. NEW composite unique (company_id + name)
    op.create_unique_constraint(
        "uq_permission_company_name",
        "permissions",
        ["company_id", "name"]
    )


def downgrade():
    # rollback composite unique
    op.drop_constraint(
        "uq_permission_company_name",
        "permissions",
        type_="unique"
    )

    # restore old unique on name
    op.create_unique_constraint(
        "UQ__permissi__72E12F1B4A62892D",
        "permissions",
        ["name"]
    )

from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

from auth.database import Base

# ✅ IMPORT ALL MODELS
import models.UserModel
import models.TaskModel
import models.PermissionModel
import models.RoleModel
import models.RolePermissionMapping
import models.UserRoleMapping
import models.UserActivityLog

import models.DesignationModel

import models.EmpModel.EducationalInfo
import models.EmpModel.EmpDocument
import models.EmpModel.ProfessionalExperience
import models.EmpModel.PersonalInfo
import models.EmpModel.OfficialIfo
import models.EmpModel.EmpProfileMaping




config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
        compare_server_default=False,  # ⭐ IMPORTANT
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            compare_server_default=False,  # ⭐ IMPORTANT
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

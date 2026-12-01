from alembic import context
from sqlalchemy import pool, create_engine

from app.config import Settings

provided_connection = context.config.attributes.get("connection")
url = Settings().database_url()
if url is None and provided_connection is None:
    raise RuntimeError("PostgreSQL credentials required for migration")

if context.is_offline_mode():
    context.configure(url=url, literal_binds=True, dialect_opts={"paramstyle": "named"})
    with context.begin_transaction():
        context.run_migrations()
elif provided_connection is not None:
    context.configure(connection=provided_connection)
    with context.begin_transaction():
        context.run_migrations()
else:
    engine = create_engine(url, poolclass=pool.NullPool, connect_args={"connect_timeout": 5})
    try:
        with engine.connect() as connection:
            context.configure(connection=connection)
            with context.begin_transaction():
                context.run_migrations()
    finally:
        engine.dispose()

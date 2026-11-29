"""Execute inside API container after migration."""
from sqlalchemy import text
from app.config import Settings
from app.database import Database


settings = Settings()
db = Database(settings)
try:
    db.check()
    with db.engine.connect() as connection:
        assert connection.execute(text("SELECT current_database() ")).scalar_one() == settings.postgres_db
        assert connection.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "0001_initial"
        connection.execute(text("SELECT key, value FROM platform_metadata LIMIT 1"))
    print("PASS: real PostgreSQL and initial migration")
finally:
    db.close()

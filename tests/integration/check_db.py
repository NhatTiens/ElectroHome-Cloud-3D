"""Execute inside API container after migration."""
from sqlalchemy import text
from app.config import Settings
from app.database import Database
from app.project_contract import inspect_snapshot
from electrohome_schema import ProjectSnapshot


settings = Settings()
db = Database(settings)
try:
    db.check()
    with db.engine.connect() as connection:
        assert connection.execute(text("SELECT current_database() ")).scalar_one() == settings.postgres_db
        assert connection.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "0001_initial"
        connection.execute(text("SELECT key, value FROM platform_metadata LIMIT 1"))
    assert ProjectSnapshot.model_json_schema()["properties"]["schema_version"]["const"] == "1.0.0"
    assert callable(inspect_snapshot)
    print("PASS: real PostgreSQL, initial migration and project contract imports")
finally:
    db.close()

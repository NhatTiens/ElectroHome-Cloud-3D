from functools import cached_property

from sqlalchemy import Engine, create_engine, text

from app.config import Settings


class Database:
    def __init__(self, settings: Settings):
        self.settings = settings

    @cached_property
    def engine(self) -> Engine:
        url = self.settings.database_url()
        if url is None:
            raise RuntimeError("Database credentials not configured")
        return create_engine(url, pool_pre_ping=True, pool_timeout=3,
                             connect_args={"connect_timeout": 3})

    def check(self) -> None:
        with self.engine.connect() as connection:
            if connection.execute(text("SELECT 1")).scalar_one() != 1:
                raise RuntimeError("Unexpected database response")

    def close(self) -> None:
        engine = self.__dict__.get("engine")
        if engine is not None:
            engine.dispose()

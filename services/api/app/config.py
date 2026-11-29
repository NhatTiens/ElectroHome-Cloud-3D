from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="", extra="ignore")
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "electrohome"
    postgres_user: str = "electrohome"
    postgres_password: SecretStr | None = None
    log_level: str = "INFO"

    def database_url(self) -> URL | None:
        if not self.postgres_password or not self.postgres_password.get_secret_value():
            return None
        return URL.create(
            "postgresql+psycopg", username=self.postgres_user,
            password=self.postgres_password.get_secret_value(),
            host=self.postgres_host, port=self.postgres_port, database=self.postgres_db,
        )

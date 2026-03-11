from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    APP_NAME: str = "RRHH Vacantes Service"
    APP_VERSION: str = "1.0.0"
    API_PORT: int = 8000
    DEBUG: bool = True

    MYSQL_HOST: str = "172.30.160.1"
    MYSQL_PORT: int = 3306
    MYSQL_USER: str = "api_user"
    MYSQL_PASSWORD: str = "12345678"
    MYSQL_DATABASE: str = "rrhh_vacantes"

    RABBITMQ_HOST: str = "localhost"
    RABBITMQ_PORT: int = 5672
    RABBITMQ_USER: str = "guest"
    RABBITMQ_PASSWORD: str = "guest"
    RABBITMQ_QUEUE: str = "rrhh.vacancies.created"

    PORTAL_FILE: Path = BASE_DIR / "data" / "portal_interno.txt"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def mysql_url(self) -> str:
        return (
            f"mysql+pymysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}"
            f"@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DATABASE}"
        )


settings = Settings()

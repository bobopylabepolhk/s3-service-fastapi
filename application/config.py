from enum import Enum

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Environment(str, Enum):
    """Environment of the application.

    Attributes:
        LOCAL: Local development environment.
        STAGING: Staging environment.
        PRODUCTION: Production environment.
    """

    LOCAL = "LOCAL"
    STAGING = "STAGING"
    PRODUCTION = "PRODUCTION"

    @property
    def is_debug(self) -> bool:
        return self in self.LOCAL

    @property
    def is_deployed(self) -> bool:
        return self in (self.STAGING, self.PRODUCTION)


class EnvironmentConfig(BaseSettings):
    """Configuration for the environment of the application.

    Attributes:
        ENVIRONMENT: The environment of the application.
        HOST: The host the server runs on.
        PORT: The port the server listens on.
        APP_NAME: The name of the application.
        APP_VERSION: The version of the application.
        APP_DESCRIPTION: The description of the application.
    """

    ENVIRONMENT: Environment = Environment.LOCAL
    HOST: str = "0.0.0.0"
    PORT: int = 8005
    APP_NAME: str = "File service"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "file service"


class DatabaseConfig(BaseSettings):
    """Configuration for the database of the application.

    Attributes:
        POSTGRES_HOST: The host of the PostgreSQL database.
        POSTGRES_PORT: The port of the PostgreSQL database.
        POSTGRES_DB: The name of the PostgreSQL database.
        POSTGRES_USER: The user of the PostgreSQL database.
        POSTGRES_PASSWORD: The password of the PostgreSQL database.
        POOL_SIZE: The size of the connection pool.
        MAX_OVERFLOW: The maximum overflow of the connection pool.
    """

    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str

    POOL_SIZE: int = 30
    MAX_OVERFLOW: int = 20


class AWSConfig(BaseSettings):
    AWS_S3_BUCKET: str
    AWS_S3_REGION: str
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str


class CacheConfig(BaseSettings):
    PERMISSIONS_CACHE_STD_TTL: int = 300  # 5 minutes.
    CACHE_CONTROL_MAX_AGE: int = 31536000  # 1 year.
    ONE_TIME_ACCESS_TOKEN_TTL_SECONDS: int = 60


class AuthConfig(BaseSettings):
    AUTH_HEADER_NAME: str = "Authorization"
    AUTH_COOKIE_NAME: str = "ACCESS_TOKEN"


class URLConfig(BaseSettings):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_service_credentials()

    DEPLOYED_URL: str
    BAU_SERVICE_ROOT_PATH: str = "/api/bau"
    BAU_SERVICE_TIMEOUT: int = 60

    ADVISER_USERNAME: str = "adviser"
    ADVISER_HASHED_PASSWORD: str = "$2b$12$vcPzrluHA17maxOv82w9r.xRtv6bF01vEpcJPc4VcMKfCJ6WwpKNS"

    BAU_USERNAME: str = "bau"
    BAU_HASHED_PASSWORD: str = "$2b$12$vcPzrluHA17maxOv82w9r.xRtv6bF01vEpcJPc4VcMKfCJ6WwpKNS"

    SERVICES_CREDENTIALS: dict = {}

    def set_service_credentials(self):
        self.SERVICES_CREDENTIALS = {
            self.ADVISER_USERNAME: self.ADVISER_HASHED_PASSWORD,
            self.BAU_USERNAME: self.BAU_HASHED_PASSWORD,
        }


class Settings(
    EnvironmentConfig,
    DatabaseConfig,
    AWSConfig,
    CacheConfig,
    URLConfig,
    AuthConfig,
):
    """The settings of the application."""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    DEBUG: bool = False

    DB_DRIVERNAME : str = "mysql+asyncmy"
    DB_HOST : str
    DB_PORT : int
    DB_DATABASE : str
    DB_USERNAME : str
    DB_PASSWORD : str

    REDIS_HOST: str
    REDIS_PORT: int
    REDIS_DB: int

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()    
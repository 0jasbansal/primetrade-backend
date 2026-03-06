from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):
    database_hostname: str
    database_username: str
    database_name: str
    database_password: str
    database_port: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    # This is the key change for Pydantic V2
    model_config = SettingsConfigDict(env_file=".env")

settings=Settings()


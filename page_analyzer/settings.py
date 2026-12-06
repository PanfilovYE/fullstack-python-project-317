from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    secret_key: str = 'test-secret-key'
    database_url: str = 'sqlite+aiosqlite:///./test.db'

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore',
    )

    @field_validator('database_url')
    @classmethod
    def add_async_driver(cls, v: str) -> str:
        if v.startswith('postgres://'):
            v = v.replace('postgres://', 'postgresql://', 1)
        if v.startswith('postgresql://'):
            v = v.replace('postgresql://', 'postgresql+asyncpg://', 1)
        return v


settings = Settings()

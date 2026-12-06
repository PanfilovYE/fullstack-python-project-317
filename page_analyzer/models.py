from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Url(SQLModel, table=True):
    __tablename__ = 'urls'

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(unique=True, max_length=255)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )


class UrlCheck(SQLModel, table=True):
    __tablename__ = 'url_checks'

    id: int | None = Field(default=None, primary_key=True)
    url_id: int = Field(foreign_key='urls.id', index=True)
    status_code: int | None = Field(default=None)
    h1: str | None = Field(default=None, max_length=255)
    title: str | None = Field(default=None, max_length=255)
    description: str | None = Field(default=None, max_length=255)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )

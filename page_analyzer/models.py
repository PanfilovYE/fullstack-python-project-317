from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Url(SQLModel, table=True):
    __tablename__ = 'urls'

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(unique=True, max_length=255)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )

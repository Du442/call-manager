from sqlmodel import SQLModel, Field


class RequestCreate(SQLModel):
    title: str = Field(max_length=150)
    desc: str
    photo: str | None = Field(default=None, max_length=500)


class ResponseCreate(SQLModel):
    message: str
    photo_url: str | None = Field(default=None, max_length=500)


class ResponseUpdate(SQLModel):
    message: str | None = Field(default=None)
    photo_url: str | None = Field(default=None, max_length=500)
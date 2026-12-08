from sqlmodel import SQLModel, Field

class RequestCreate(SQLModel):
    title: str = Field(max_length=150)
    desc: str
    photo: str | None = Field(default=None, max_length=500)
    client_id: int | None = None

class ResponseBase(SQLModel):
    message: str
    author_name: str | None = Field(default=None, max_length=120)
    photo_url: str | None = Field(default=None, max_length=500)

class ResponseCreate(ResponseBase):
    pass

class ResponseUpdate(ResponseBase):
    pass
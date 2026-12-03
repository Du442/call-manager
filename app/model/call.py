from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, timezone
from typing import Literal
from enum import Enum

class RequestResponseStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"

class Request(SQLModel, table=True):
    __tablename__="request"
    
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(max_length=150)
    desc: str
    status: RequestResponseStatus = Field(default=RequestResponseStatus.OPEN)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    photo: str | None = Field(default=None, max_length=500)
    
    # Preparing to connect to clients table
    client_id: int | None = Field(foreign_key="client.id")

    client: Client | None = Relationship(back_populates="requests")

class Response(SQLModel, table=True):
    __tablename__="response"

    id: int | None = Field(default=None, primary_key=True)
    request_id: int = Field(foreign_key="request.id", index=True)
    message: str
    sender_type: Literal["client", "support"] = Field(default="support")
    author_name: str | None = Field(default=None, max_length=120)
    photo_url: str | None = Field(default=None, max_length=500)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Client(SQLModel, table=True):
    __tablename__="client"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=90)
    email: str = Field(max_length=150, index=True)

    requests: list["Request"] = Relationship(back_populates="client")

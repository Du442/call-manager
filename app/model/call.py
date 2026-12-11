from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, timezone
from typing import Literal
from enum import Enum

class RequestResponseStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"

class UserRoles(str, Enum):
    CLIENT = "client"
    SUPPORT = "support"
    ADMIN = "admin"

class Request(SQLModel, table=True):
    __tablename__="request"
    
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(max_length=150)
    desc: str
    status: RequestResponseStatus = Field(default=RequestResponseStatus.OPEN)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    photo: str | None = Field(default=None, max_length=500)
    
    # Preparing to connect to clients table
    client_id: int = Field(foreign_key="user.id", index=True)

    # Relationship with User table
    client: "User" | None = Relationship(back_populates="requests")

    # Relationship with response table
    responses: list["Response"] = Relationship(back_populates="request")

class Response(SQLModel, table=True):
    __tablename__="response"

    id: int | None = Field(default=None, primary_key=True)
    request_id: int = Field(foreign_key="request.id", index=True)
    message: str
    author_id: int = Field(foreign_key="user.id", index=True)
    photo_url: str | None = Field(default=None, max_length=500)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    # Relationship with Request table
    request: "Request" | None = Relationship(back_populates="responses")

    # Relationship with user table
    author: "User" | None = Relationship(back_populates="responses")

class UserSession(SQLModel, table=True):
    __tablename__="user_session"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    token_hash: str = Field(max_length=64, unique=True, index=True)
    expires_at: int
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    user: "User" | None = Relationship(back_populates="sessions")
    

class User(SQLModel, table=True):
    __tablename__="user"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=90)
    email: str = Field(max_length=150, index=True, unique=True)
    hashed_password: str = Field(max_length=255)
    role: UserRoles = Field(default=UserRoles.CLIENT)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    # Relationship with Request table
    requests: list["Request"] = Relationship(back_populates="client")

    # Relationship with response table
    responses: list["Response"] = Relationship(back_populates="author")

    # Relationship with user session table
    sessions: list["UserSession"] = Relationship(back_populates="user")
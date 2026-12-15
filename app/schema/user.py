from sqlmodel import SQLModel, Field
from pydantic import ConfigDict
from app.model.call import UserRoles

class UserCreate(SQLModel):
    name: str = Field(max_length=90)
    email: str
    password: str = Field(min_length=12)

class UserRead(SQLModel):
    model_config = ConfigDict(from_attributes = True)

    id: int
    name: str
    email: str
    role: UserRoles
    is_active: bool

class UserLogin(SQLModel):
    email: str
    password: str
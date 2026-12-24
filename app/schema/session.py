from sqlmodel import SQLModel

class UserAuth(SQLModel):
    email: str
    password: str
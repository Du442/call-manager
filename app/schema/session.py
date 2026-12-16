from sqlmodel import SQLModel

class UserAuth:
    email: str
    password: str
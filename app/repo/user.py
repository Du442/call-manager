from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from app.model.call import User
from app.schema.user import UserCreate

class UserRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)

        result = await self.session.exec(statement)

        return result.first()

    async def get_by_id(self, user_id: int) -> User | None:
        statement = await self.session.get(User, user_id)

        if not statement:
            return None

        return statement

    async def create_user(self, data: User) -> User:
        self.session.add(data)
        await self.session.commit()
        await self.session.refresh(data)

        return data

    async def get_user_admin(self, name: str) -> User | None:
        statement = select(User).where(User.name == name)

        user = self.session.exec(statement)

        if not user:
            return None

        if user.role != "admin":
            return None

        return user
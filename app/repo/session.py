from app.schema.session import UserAuth
from app.model.call import UserSession
from sqlmodel import select, SQLModel, delete
from sqlmodel.ext.asyncio.session import AsyncSession

class SessionRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user_session: UserSession) -> UserSession:
        self.session.add(user_session)
        await self.session.commit()
        await self.session.refresh(user_session)

        return user_session

    async def get_by_token_hash(self, token:str) -> UserSession | None:
        statement = select(UserSession).where(UserSession.token_hash == token)

        result = await self.session.exec(statement)

        return result.first()

    async def delete(self, user_session: UserSession) -> None:
        await self.session.delete(user_session)
        await self.session.commit()

        return None

    async def delete_by_user_id(self, user_id: int) -> None:
        statement = delete(UserSession).where(UserSession.user_id == user_id)

        await self.session.exec(statement)
        await self.session.commit()

        return None
from app.schema.session import UserAuth
from app.model.call import UserSession
from sqlmodel import select, SQLModel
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

        if not statement:
            return None

        result = await self.session.exec(statement)

        return result.first()

    async def delete(self, user_session: UserSession, user_id: int) -> None:
        user = await self.session.get(user_session, user_id)

        await self.session.delete(user)
        await self.session.commit()

        return None
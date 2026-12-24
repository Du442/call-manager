from app.repo.session import SessionRepository
from app.schema.session import UserAuth
from app.model.call import UserSession, User
from app.repo.user import UserRepository
from fastapi import HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession
from starlette.concurrency import run_in_threadpool
from app.core.security import generate_session_token, hash_session_token, verify_password
import time

SESSION_DURATION = 8 * 60 * 60

class AuthService:
    def __init__(self, session_repository: SessionRepository, user_repository: UserRepository):
        self.session_repository = session_repository
        self.user_repository = user_repository

    async def login(self, user: UserAuth) -> str:
        
        selected_user = await self.user_repository.get_by_email(user.email)

        if not selected_user:
            raise HTTPException(status_code=401, detail="Invalid credentials")
    
        valid_password = await run_in_threadpool(
            verify_password,
            user.password,
            selected_user.hashed_password,
        )

        if not valid_password or not selected_user.is_active:
            raise HTTPException(
                status_code=401,
                detail="Invalid credentials"
            )
        
        session_token = generate_session_token()

        hashed_token = hash_session_token(session_token)

        expires_at = int(time.time() + SESSION_DURATION)

        user_session = UserSession(
            user_id=selected_user.id,
            token_hash=hashed_token,
            expires_at=expires_at
        )

        await self.session_repository.create(user_session)

        return session_token

    async def get_current_user(self, token: str) -> User:
        hashed_token = hash_session_token(token)

        selected_session = await self.session_repository.get_by_token_hash(token=hashed_token)

        if not selected_session:
            raise HTTPException(status_code=401, detail="Invalid credentials")

        if selected_session.expires_at <= int(time.time()):
            raise HTTPException(
            status_code=401,
            detail="Session expired"
        )

        user = await self.user_repository.get_by_id(selected_session.user_id)

        if not user or not user.is_active:
            raise HTTPException(status_code=401, detail="Invalid account")
            
        return user

    async def logout(self, token: str) -> None:
        hashed_token = hash_session_token(token)

        selected_session = await self.session_repository.get_by_token_hash(token=hashed_token)

        await self.session_repository.delete(selected_session)

        return None

    async def logout_all(self, user_id: int) -> None:
        await self.session_repository.delete_by_user_id(user_id)

        return None 
        
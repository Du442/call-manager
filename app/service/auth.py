from app.repo.session import SessionRepository
from app.schema.session import UserAuth
from app.model.call import UserSession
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

        if not valid_password or selected_user.is_active:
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
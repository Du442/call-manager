from app.db.db_conn import get_session
from fastapi import Depends, Request
from typing import Annotated
from sqlmodel.ext.asyncio.session import AsyncSession
from app.repo.call import RequestRepository
from app.repo.user import UserRepository
from app.service.user import UserService

SessionDep = Annotated[
    AsyncSession,
    Depends(get_session)
]

# Call Repository

async def get_call_repo(session: AsyncSession = Depends(get_session)) -> RequestRepository:
    return RequestRepository(session)

CallRepoDep = Annotated[RequestRepository, Depends(get_call_repo)]

# User Repository

async def get_user_repo(session: AsyncSession = Depends(get_session)) -> UserRepository:
    return UserRepository(session)

UserRepoDep = Annotated[UserRepository, Depends(get_user_repo)]

# User Service

async def get_user_service(repository: UserRepoDep) -> UserService:
    return UserService(repository)

UserServDep = Annotated[UserService, Depends(get_user_service)]

# Get session token

async def get_session_token(request: Request) -> str | None:
    token = request.cookies.get()



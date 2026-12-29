from app.schema.user import UserRoles
from app.db.db_conn import get_session
from fastapi import Depends, Request, HTTPException
from typing import Annotated
from sqlmodel.ext.asyncio.session import AsyncSession
from app.repo.call import RequestRepository
from app.repo.user import UserRepository
from app.repo.session import SessionRepository
from app.service.user import UserService
from app.service.auth import AuthService
from app.model.call import User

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

# Session Repository

async def get_session_repo(session: AsyncSession = Depends(get_session)) -> SessionRepository:
    return SessionRepository(session)

SessionRepoDep = Annotated[SessionRepository, Depends(get_session_repo)]

# Session Service

async def get_auth_service(session_repository: SessionRepoDep, user_repository: UserRepoDep) -> AuthService:
    return AuthService(
        session_repository=session_repository,
        user_repository=user_repository
    )

SessionServDep = Annotated[AuthService, Depends(get_auth_service)]

# Current User Dep

async def get_current_user(request: Request, service: SessionServDep) -> User:
    cookie = request.cookies.get("session_id")

    if not cookie:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )

    current_user = await service.get_current_user(cookie)

    return current_user

CurrentUserDep = Annotated[User, Depends(get_current_user)]

async def require_admin(current_user: CurrentUserDep) -> User:
    
    if current_user.role == UserRoles.USER:
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return current_user

AdminDep = Annotated[User, Depends(require_admin)]

async def require_standard_user(current_user: CurrentUserDep) -> User:

    if not current_user:
        raise HTTPException(
            status_code=403,
            detail="Standard user access requred"
        )
    
    return current_user

StandardUserDep = Annotated[User, Depends(require_standard_user)]
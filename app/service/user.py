from app.repo.user import UserRepository
from app.schema.user import UserCreate, UserRoles
from app.model.call import User
from fastapi import HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession
from starlette.concurrency import run_in_threadpool
from sqlalchemy.exc import IntegrityError
from app.core.security import hash_password

class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    async def register(self, data: UserCreate) -> User:  
        existing_user = await self.repository.get_by_email(data.email)

        if existing_user:
            raise HTTPException(
                status_code=409,
                detail="E-mail já cadastrado"
            )

        hashed_password = await run_in_threadpool(
            hash_password,
            data.password
        )

        user = User(**data.model_dump(exclude={"password"}),
                    hashed_password=hashed_password,
                    role=UserRoles.USER)

        return await self.repository.create_user(user)
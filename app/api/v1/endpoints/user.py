from fastapi import APIRouter, Depends, status
from sqlmodel.ext.asyncio.session import AsyncSession

from app.db.db_conn import init_db
from app.schema.user import UserCreate, UserRead
from app.service.user import UserService
from app.model.call import User
from app.dependencies import UserRepoDep, UserServDep

router = APIRouter()

@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register_user(data: UserCreate, service: UserServDep) -> UserRead:
    user = await service.register(data)

    return UserRead.model_validate(user)
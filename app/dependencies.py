from app.db.db_conn import get_session
from fastapi import Depends
from typing import Annotated
from sqlmodel.ext.asyncio.session import AsyncSession
from app.repo.call import CallRepo

async def get_call_repo(session: AsyncSession = Depends(get_session)) -> CallRepo:
    return CallRepo(session)

CallRepoDep = Annotated[CallRepo, Depends(get_call_repo)]

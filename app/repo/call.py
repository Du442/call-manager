from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from app.schema.call import RequestCreate, ResponseCreate, ResponseUpdate
from app.model.call import Request, Response

class CallRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def open_call(self, call: RequestCreate) -> Request:
        call = Request.model_validate(call)

        self.session.add(call)
        await self.session.commit()
        await self.session.refresh(call)

        return call
        
    async def list_calls(self):
        list_call = self.sesison.exec(select(Request)).all()

        return await list_call

    async def list_call(self, call_id: int) -> Request | None:
        call = await self.session.get(Request, call_id)

        if not call:
            return None

        return call


from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select, SQLModel
from app.schema.call import RequestCreate, ResponseCreate, ResponseUpdate
from app.model.call import Request, Response, User, UserRoles

class RequestRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, client_id: int, call: RequestCreate) -> Request:
        new_request = Request(client_id=client_id, **call.model_dump())

        self.session.add(new_request)
        await self.session.commit()
        await self.session.refresh(new_request)

        return new_request
        
    async def list_calls_by_role(self, user: User) -> list[Request]:

        if user.role == UserRoles.USER:

            list_call = await self.session.exec(select(Request).where(Request.client_id == user.id))

            return list_call.all()

        else:

            list_calls = await self.session.exec(select(Request))

            return list_calls.all()

    async def list_call_by_role(self, 
                        call_id: int,
                        user: User) -> Request | None:
        
        if user.role == UserRoles.USER:

            statement = select(Request).where(Request.id == call_id, Request.client_id == user.id)

            result = await self.session.exec(statement)

            return result.first()

        elif user.role == UserRoles.ADMIN:

            statement = select(Request).where(Request.id == call_id)

            result = await self.session.exec(statement)

            return result.first()

        else:

            return None

    async def update_call(self, call_id: int, call: ResponseUpdate) -> Response | None:
        get_call = await self.session.get(Response, call_id)

        if not call:
            return None

        call_model = await call.model_dump()
        get_call.sqlmodel_update(call_model)

        self.session.add(get_call)
        await self.session.commit()
        await self.session.refresh(get_call)
        return await get_call

    async def get_history_by_id(self, client_id: int) -> list[Request]:
        state = (
            select(Request)
            .where(Request.client_id == client_id)
            .order_by(Request.created_at.desc())
        )
        return await list(self.session.exec(state).all())
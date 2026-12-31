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
        
    async def list_calls_by_role(self, 
                                 owner_id: int | None,
                                 ) -> list[Request]:

        statement = select(Request)

        if owner_id is not None:
            statement = statement.where(Request.client_id == owner_id)

        result = await self.session.exec(statement)

        return result.all()
        

    async def list_call_by_role(self, 
                        call_id: int,
                        owner_id: int | None) -> Request | None:
        
        statement = select(Request).where(Request.id == call_id)

        if owner_id is not None:
            statement = statement.where(Request.client_id == owner_id)

        result = await self.session.exec(statement)

        return result.first()

    async def get_responses(self, request_id: int) -> list[Response]:

        statement = select(Response).where(
            Response.request_id == request_id
            ).order_by(
                Response.created_at,
                Response.id
            )

        result = await self.session.exec(statement)

        return result.all()

    async def create_response(self, request_id: int, data: ResponseCreate) -> Response:

        pass
        # stopped here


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
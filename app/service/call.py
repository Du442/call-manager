from app.repo.call import RequestRepository
from app.schema.call import RequestCreate
from app.model.call import Request, User, UserRoles, Response
from fastapi import HTTPException
from sqlmodel import select

class CallService:

    def __init__(self, repo: RequestRepository):
        self.repo = repo

    async def create_request(self, current_user: User, request: RequestCreate) -> Request:
        if current_user.role == UserRoles.ADMIN:
            raise HTTPException(
                status_code=403,
                detail="Access Denied"
            )

        owner_id = current_user.id
        
        request = await self.repo.create(owner_id, request)

        return request

    async def list_requests(self, current_user: User) -> list[Request]:

        if current_user.role == UserRoles.ADMIN:

            request = await self.repo.list_calls_by_role(owner_id=None)

        elif current_user.role == UserRoles.USER:

            request = await self.repo.list_calls_by_role(current_user.id)

        else:
            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )

        if request is None:
            raise HTTPException(
                status_code=404,
                detail="Request not found"
            )

        return request
            
    async def get_request(self, current_user: User, call_id: int) -> Request | None:

        if current_user.role == UserRoles.ADMIN:

            request = await self.repo.list_call_by_role(call_id, owner_id=None)

        elif current_user.role == UserRoles.USER:

            request = await self.repo.list_call_by_role(call_id, owner_id=current_user.id)

        else:
            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )

        if request is None:
            raise HTTPException(
                status_code=404,
                detail="Request not found"
            )

        return request

    async def get_responses(self, request_id: int, current_user: User) -> list[Response]:

        selected_chat = await self.get_request(current_user, request_id)

        responses = await self.repo.get_responses(selected_chat.id)

        return responses

    async def create_response(self, request_id: int, current_user: User):
        pass
        #stopped here
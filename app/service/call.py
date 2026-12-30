from app.repo.call import RequestRepository
from app.schema.call import RequestCreate
from app.model.call import Request, User, UserRoles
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

        requests_by_id = await self.repo.list_calls_by_role(current_user)

        return requests_by_id

    async def get_request(self, current_user: User, call_id: int) -> Request | None:

        request_by_call_id = await self.repo.list_call_by_role(call_id, current_user)

        return request_by_call_id
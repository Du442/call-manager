from app.repo.call import RequestRepository
from app.schema.call import RequestCreate
from app.model.call import Request, User, UserRoles
from fastapi import HTTPException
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
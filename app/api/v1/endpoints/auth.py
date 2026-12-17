from fastapi import APIRouter, Response, Request
from app.dependencies import SessionRepoDep, SessionServDep, UserRepoDep
from app.schema.session import UserAuto

router = APIRouter()

@router.post("/login")
async def login(data: UserAuth, service: SessionServDep) -> str:
    login = await service.login(data)

    return login

@router.get("/me")
async def me(token: str, service: SessionRepoDep):
    user = await service.get_by_token_hash(token)

    return user
@router.post("/logout")
async def logout(response: Response):
    cookie = response.set_cookie()

@router.post("/logout-all")
async def logout_all(request: Request, response: Response):
    pass

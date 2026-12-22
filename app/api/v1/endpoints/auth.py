from fastapi import APIRouter, Response, Request
from app.dependencies import SessionRepoDep, SessionServDep, UserRepoDep, CurrentUserDep
from app.schema.session import UserAuth
from app.schema.user import UserRead
from app.core.security import verify_password, verify_token, hash_session_token
from app.service.auth import SESSION_DURATION
from app.model.call import UserSession

router = APIRouter()

@router.post("/login")
async def login(data: UserAuth, service: SessionServDep, response: Response) -> dict:
    session_token = await service.login(data)

    response.set_cookie(
        key="session_id",
        value=session_token,
        secure=False,
        httponly=False,
        max_age=SESSION_DURATION,
        samesite="lax",
        path="/",
    )

    return {"message": "Login successful"}

@router.get("/me", response_model=UserRead)
async def me(current_user: CurrentUserDep):
    user = UserRead.model_validate(current_user)

    return user
    

@router.post("/logout")
async def logout(service: SessionRepoDep, request: Request, user_session: UserSession):
    token = request.cookies.get()

    token_hashed = hash_session_token(token)
    
    user = service.get_by_token_hash(token_hashed)


@router.post("/logout-all")
async def logout_all(request: Request, response: Response):
    pass

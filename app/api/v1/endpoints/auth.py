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
    

@router.post("/logout", status_code=204)
async def logout(response: Response, request: Request, service: SessionServDep):
    token = request.cookies.get("session_id")

    if token:
        await service.logout(token)

    response.delete_cookie("session_id")

    return None


@router.post("/logout-all", status_code=204)
async def logout_all(response: Response, service: SessionServDep, current_user: CurrentUserDep) -> None:
    
    await service.logout_all(current_user.id)

    response.delete_cookie("session_id")

    return None

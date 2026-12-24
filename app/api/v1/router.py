from fastapi import APIRouter
from app.api.v1.endpoints import auth, user

api_router = APIRouter()

# User routes

api_router.include_router(
    user.router,
    prefix="/users",
    tags=["Users"]
)

api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"]
)
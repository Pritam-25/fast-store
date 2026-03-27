from fastapi import APIRouter, Depends, Response, status
from sqlmodel.ext.asyncio.session import AsyncSession
from app.core.database import get_session
from app.core.config import env
from app.services.auth_service import AuthService
from app.schemas import TokenResponse, UserLogin, UserResponse, UserCreate
from shared.base_response import BaseResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    response_model=BaseResponse[UserResponse],
    status_code=status.HTTP_201_CREATED,
)
async def register_user(data: UserCreate, session: AsyncSession = Depends(get_session)):
    auth_service = AuthService(session)
    user = await auth_service.register_user(data.username, data.email, data.password)
    return BaseResponse(
        success=True,
        message="User registered successfully",
        data=user,
    )


@router.post(
    "/login",
    response_model=BaseResponse[TokenResponse],
    status_code=status.HTTP_200_OK,
)
async def login_user(
    data: UserLogin,
    response: Response,
    session: AsyncSession = Depends(get_session),
):
    auth_service = AuthService(session)
    token = await auth_service.login_user(data.email, data.password)
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=env.AUTH_COOKIE_SECURE,
        samesite="lax",
        path="/",
        max_age=7 * 24 * 60 * 60,
    )
    return BaseResponse(
        success=True,
        message="Login successful",
        data=TokenResponse(access_token=token),
    )

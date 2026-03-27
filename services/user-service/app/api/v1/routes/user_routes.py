from fastapi import APIRouter, Depends, status
from app.services import get_user_purchase_service
from shared.jwt_utils import verify_token
from shared.base_response import BaseResponse
from shared.exception import AppException


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def list_users_placeholder():
    return BaseResponse(
        success=True,
        message="Users endpoint is ready",
        data={},
    )


@router.get("/me")
async def get_current_user(token: dict = Depends(verify_token)):
    user_id = token.get("user_id")
    return BaseResponse(
        success=True,
        message="Current user fetched successfully",
        data={"user_id": user_id},
    )


@router.get("/{user_id}/purchases/{product_id}")
async def get_user_purchase(
    user_id: str, product_id: str, token: dict = Depends(verify_token)
):

    print(f"token user_id: {token.get('user_id')}, requested user_id: {user_id}")
    token_user_id = token.get("user_id")

    if token_user_id != user_id:
        raise AppException(
            message="Unauthorized",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    data = await get_user_purchase_service(user_id, product_id)

    return BaseResponse(
        success=True,
        message="User purchase details fetched successfully",
        data=data,
    )

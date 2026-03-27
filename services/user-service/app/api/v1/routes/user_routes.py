from fastapi import APIRouter
from app.services import get_user_purchase_service

from shared.base_response import BaseResponse


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def list_users_placeholder():
    return BaseResponse(
        success=True,
        message="Users endpoint is ready",
        data={},
    )


@router.get("/{user_id}/purchases/{product_id}")
async def get_user_purchase(user_id: str, product_id: str):
    data = await get_user_purchase_service(user_id, product_id)

    return BaseResponse(
        success=True,
        message="User purchase details fetched successfully",
        data=data,
    )

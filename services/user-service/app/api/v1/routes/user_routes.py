from fastapi import APIRouter

from shared.base_response import BaseResponse


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def list_users_placeholder():
    return BaseResponse(
        success=True,
        message="Users endpoint is ready",
        data={},
    )
from fastapi import APIRouter
from app.api.v1.routes.auth_routes import router as auth_router
from app.api.v1.routes.user_routes import router as user_router

api_router = APIRouter()

# atach feature routers to the main api router
api_router.include_router(auth_router)
api_router.include_router(user_router)

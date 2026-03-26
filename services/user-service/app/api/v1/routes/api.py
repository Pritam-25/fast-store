from fastapi import APIRouter
from app.api.v1.routes import auth_routes, user_routes

api_router = APIRouter()

# atach feature routers to the main api router
api_router.include_router(auth_routes.router)
api_router.include_router(user_routes.router)

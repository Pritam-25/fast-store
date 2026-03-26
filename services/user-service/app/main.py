from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.exceptions import RequestValidationError
import grpc
import app.grpc.product_pb2 as product_pb2
import app.grpc.product_pb2_grpc as product_pb2_grpc
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import env
from shared.exception_handler import app_exception_handler, validation_exception_handler
from shared.exception import AppException
from shared.base_response import BaseResponse
from app.api.v1.routes import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    yield
    # Shutdown (optional)
    # cleanup here


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=env.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)

app.include_router(api_router, prefix="/api/v1", tags=["version 1"])


@app.get("/")
async def root():
    return {"message": "Welcome to the User Service!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}

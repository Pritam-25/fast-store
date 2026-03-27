import os

import grpc
from fastapi import status

from app.grpc.stubs import product_pb2, product_pb2_grpc
from shared.exception import AppException
from app.core.config import env


PRODUCT_GRPC_TARGET = env.PRODUCT_GRPC_TARGET


async def get_product_details(product_id: str):
    try:
        async with grpc.aio.insecure_channel(PRODUCT_GRPC_TARGET) as channel:
            stub = product_pb2_grpc.ProductStub(channel)

            response = await stub.GetProduct(
                product_pb2.GetProductRequest(id=product_id)
            )

            return {"id": response.id, "name": response.name, "price": response.price}
    except grpc.aio.AioRpcError as exc:
        raise AppException(
            message=f"Product service unavailable at {PRODUCT_GRPC_TARGET}: {exc.details()}",
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

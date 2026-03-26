import grpc
from app.grpc.stubs import product_pb2, product_pb2_grpc


async def get_product_details(product_id: str):
    async with grpc.aio.insecure_channel("product-service:50051") as channel:
        stub = product_pb2_grpc.ProductStub(channel)

        response = await stub.GetProduct(product_pb2.GetProductRequest(id=product_id))

        return {"id": response.id, "name": response.name, "price": response.price}

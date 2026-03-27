from app.grpc.clients.product_client import get_product_details


async def get_user_purchase_service(user_id: str, product_id: str):
    product = await get_product_details(product_id)

    return {
        "user_id": user_id,
        "product_details": product,
        "source": "gRPC",
    }

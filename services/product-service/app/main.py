import grpc
from concurrent import futures
from app.grpc.stubs import product_pb2
from app.grpc.stubs import product_pb2_grpc


class ProductService(product_pb2_grpc.ProductServicer):
    def GetProduct(self, request, context):
        # Here you would typically fetch the product from a database
        # For demonstration, we return a hardcoded product
        return product_pb2.GetProductResponse(
            id=request.id, name="Sample Product", price=19.99
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    product_pb2_grpc.add_ProductServicer_to_server(ProductService(), server)
    server.add_insecure_port("[::]:50051")
    print("Product service is running on port 50051...")
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
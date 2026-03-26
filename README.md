# Fast Store - Setup Notes

## 1) Initialize workspace and services

```bash
# Initialize root workspace
uv init

# Initialize each FastAPI service package
uv init --app services/user-service
uv init --app services/product-service
```

## 2) Install dependencies

```bash
# User service HTTP framework
uv add "fastapi[standard]" --package user-service

# Shared ORM (root package)
uv add sqlmodel

# PostgreSQL driver for user-service
uv add "psycopg[binary]" --package user-service

# gRPC packages per service
uv add grpcio grpcio-tools --package product-service
uv add grpcio grpcio-tools --package user-service
```

## 3) Run services (from repository root)

```bash
# Start user-service on port 8001
uv run --package user-service fastapi dev services/user-service/app/main.py --port 8001

# Start product-service on port 8002
uv run --package product-service fastapi dev services/product-service/app/main.py --port 8002
```

Note:
If you run commands from inside `services/user-service`, use `app/main.py` instead of `services/user-service/app/main.py`.

## 4) Generate gRPC code

```bash
# Generate product service gRPC and message classes
uv run python -m grpc_tools.protoc -I protos --python_out=services/product-service/app/api --grpc_python_out=services/product-service/app/api protos/product.proto

# Generate user service gRPC and message classes
uv run python -m grpc_tools.protoc -I protos --python_out=services/user-service/app/api --grpc_python_out=services/user-service/app/api protos/user.proto
```

## protoc flags quick reference

| Flag                    | Meaning                                                                              |
| ----------------------- | ------------------------------------------------------------------------------------ |
| `-I protos`             | Include/import path for `.proto` files (where `protoc` looks for imports).          |
| `--python_out=...`      | Generates Python message classes from the proto definition.                          |
| `--grpc_python_out=...` | Generates gRPC client/server stubs.                                                  |
| `protos/product.proto`  | Input proto file to compile (replace with the proto you want to generate from).      |

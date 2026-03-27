# Stage 1: Build the application
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS builder
ENV UV_HTTP_TIMEOUT=120
WORKDIR /app

# Copy the pyproject.toml and uv.lock files to the container for caching dependencies
COPY pyproject.toml uv.lock ./

# install dependencies for product-service
RUN uv sync --package product-service --no-dev --frozen

# copy the rest of the application code to the container
COPY . .

# Stage 2: Create the final image
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim
WORKDIR /app/services/product-service

# copy the built application from the builder stage
COPY --from=builder /app /app
COPY --from=builder /root/.local/share/uv /root/.local/share/uv

# put the virtual environment in the PATH
ENV PATH="/app/.venv/bin:$PATH"

ENV PYTHONPATH="/app/services/product-service:/app"

# Run the FastAPI server
CMD ["python", "-m", "app.main"]


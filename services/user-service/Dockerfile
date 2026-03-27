# Stage 1: Build the application
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS builder
ENV UV_HTTP_TIMEOUT=120
WORKDIR /app

# Copy the pyproject.toml and uv.lock files to the container for caching dependencies
COPY pyproject.toml uv.lock ./

# install dependencies for user-service
RUN uv sync --package user-service --frozen --no-dev

# copy the rest of the application code to the container
COPY . .

# Stage 2: Create the final image
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim
WORKDIR /app

# copy the built application from the builder stage
COPY --from=builder /app /app
COPY --from=builder /root/.local/share/uv /root/.local/share/uv

# put the virtual environment in the PATH
ENV PATH="/app/.venv/bin:$PATH"

ENV PYTHONPATH="/app/services/user-service:/app"

# Run the FastAPI server
CMD ["fastapi", "run", "services/user-service/app/main.py", "--host", "0.0.0.0", "--port", "8080"]


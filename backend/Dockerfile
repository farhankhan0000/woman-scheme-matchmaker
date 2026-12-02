# Python base image
FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:0.12.13 /uv /uvx /bin/

WORKDIR /app

# Environment configuration
ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=0 \
    PYTHONUNBUFFERED=1

# Copy dependency files first for Docker layer caching
COPY backend/pyproject.toml backend/uv.lock backend/.python-version ./

# Install locked production dependencies
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev --no-install-project

# Copy backend package
COPY backend/ ./backend/

# Add virtual environment to PATH
ENV PATH="/opt/venv/bin:$PATH"

EXPOSE 8000

# Development server
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

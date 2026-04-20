FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    PYTHONPATH=/app/src

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

EXPOSE 5000
WORKDIR /app


COPY pyproject.toml uv.lock* ./
RUN uv pip install --system --no-cache-dir .


COPY ./alembic ./alembic
COPY ./alembic.ini .
COPY ./src ./src

ENTRYPOINT ["bash", "src/entrypoint.sh"]
FROM python:3.13-slim

#install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# copying all dependencies
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# copy the rest of the app
COPY . .

EXPOSE 8000
CMD ["uv", "run", "gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
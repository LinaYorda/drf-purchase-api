# Deployment (Docker Compose)

This runs the full stack — frontend, backend, and database — as containers alongside the existing observability stack (Prometheus/Grafana/Loki).

## Services

| Service | What it is | Port |
|---|---|---|
| `web` | nginx serving the built Vue app, proxying `/api/` to `app` | `80` |
| `app` | Django + gunicorn | `8000` |
| `db` | Postgres | `5432` |
| `prometheus`, `grafana`, `loki`, `promtail` | observability stack (see [README](../README.md#observability)) | `9090`, `3000`, `3100` |

`app` and `web` are built from their own `Dockerfile`s (repo root and `frontend/`, respectively); the rest use published images.

## Steps

1. **Clone and configure.**

   ```bash
   git clone https://github.com/LinaYorda/drf-purchase-api.git
   cd drf-purchase-api
   cp .env.example .env
   ```

   Edit `.env` — at minimum set a real `SECRET_KEY`. The `DB_*` vars in `.env.example` default to SQLite; for this Postgres-backed deployment, `docker-compose.yml` already overrides `DB_ENGINE`/`DB_HOST`/`DB_PORT` for the `app` service, so you only need to set `DB_NAME`/`DB_USER`/`DB_PASSWORD` if you want non-default Postgres credentials (otherwise `drf_purchase`/`postgres`/`postgres` is used).

2. **Build and start.**

   ```bash
   docker compose build
   docker compose up -d
   ```

3. **Run migrations** (the `app` container does not do this automatically — Postgres starts empty):

   ```bash
   docker compose exec app uv run python manage.py migrate
   ```

4. **Create an admin user and seed demo data** (optional, same commands as local dev — see [README Setup](../README.md#setup)):

   ```bash
   docker compose exec app uv run python manage.py createsuperuser
   docker compose exec app uv run python manage.py mock_data_simulator
   docker compose exec app uv run python manage.py seed_shipping_mock_data
   docker compose exec app uv run python manage.py create_groups --manager-username <name> --manager-password <pass> --employee-username <name> --employee-password <pass>
   ```

5. **Use it.** The app is at `http://localhost/` — nginx serves the Vue frontend and proxies `/api/` to Django, so frontend and API are same-origin in this deployment (the `CORS_ALLOWED_ORIGINS`/`CSRF_TRUSTED_ORIGINS` settings only matter for local dev, where frontend and backend run on different ports).

## Changing the database

Swapping to a different Postgres (e.g. a managed cloud instance instead of the `db` container) only requires changing the `DB_HOST`/`DB_USER`/`DB_PASSWORD` env values passed to the `app` service in `docker-compose.yml` — nothing in `config/settings.py` needs editing, since `DATABASES` reads entirely from environment variables (see [docs/data-model.md](data-model.md)).

## Known gaps

- No automated backup/restore for the `postgres_data` volume.
- No HTTPS/TLS termination — `web` serves plain HTTP on port 80. Put a TLS-terminating proxy (e.g. Caddy, or a cloud load balancer) in front of it for anything public-facing.

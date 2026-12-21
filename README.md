# Purchase Management System: Django REST Framework, Vue.js, TypeScript, Tailwind CSS & daisyUI

A full-stack purchase management system for a small book shop, with a Django REST Framework backend and a Vue.js frontend (styled with Tailwind CSS and daisyUI) that consumes the API.

## Used Stack

- Django and Django REST Framework (REST API)
- SQLite
- Vue.js 3 (Vite), Vue Router, TanStack Table, TypeScript
- Tailwind CSS and daisyUI
- Prometheus, Grafana, Loki + Promtail (observability — metrics, dashboards, logs)
- Docker Compose (observability stack), GitHub Actions (CI)
- uv package manager (Python), npm (frontend)

## Setup

**Prerequisites:** Python 3.13, [uv](https://docs.astral.sh/uv/), Node.js

### Backend

```bash
git clone https://github.com/LinaYorda/drf-purchase-api.git
cd drf-purchase-api
uv sync
cp .env.example .env    # fill in your own SECRET_KEY
python manage.py migrate
python manage.py createsuperuser   # follow the prompts to set your own admin login
python manage.py mock_data_simulator      # optional: seeds countries/purchases/purchased items 
python manage.py seed_shipping_mock_data  # optional: generates fake shipping tracking data
python manage.py create_groups --manager-username <name> --manager-password <pass> --employee-username <name> --employee-password <pass>  # optional: creates Managers/Employees groups + demo accounts in each
python manage.py runserver                # http://localhost:8000
```

### Frontend

In a second terminal, with the backend running:

```bash
cd frontend
npm install
npm run dev      # http://localhost:5173
```

The frontend calls the API at `http://localhost:8000`, so the backend must be running for the tables to load.

### Environment variables

Set these in `.env` (see `.env.example`):

| Variable | Description |
|---|---|
| `SECRET_KEY` | Required. Django will not start without it. |
| `DEBUG` | `True` for local development. Defaults to `False`. |
| `ALLOWED_HOSTS` | Comma-separated list, e.g. `localhost,127.0.0.1`. |

### CORS

The browser only lets the frontend call the API because `http://localhost:5173` is listed in `CORS_ALLOWED_ORIGINS` in `config/settings.py`. If you run the frontend on a different port, add that origin there, or requests will fail with a CORS error.

See [docs/deployment.md](docs/deployment.md) for running the full stack (frontend, backend, Postgres) with Docker Compose.

## Running tests

```bash
uv run python manage.py test
```

## API Endpoints

All endpoints are under `/api/`. List endpoints are paginated (100 per page, use `?page=2`).

| Endpoint | Description |
|---|---|
| `/api/countries/` | List of countries |
| `/api/purchases/` | List and create purchases (router-based viewset) |
| `/api/purchased-items/` | List all purchased items (searchable by product name) |
| `/api/purchased-items/<id>/` | Purchased item detail |
| `/api/shipping-status/<tracking_number>/` | Shipping status by tracking number |
| `/api/login/`, `/api/logout/`, `/api/me/`, `/api/csrf/` | Session-based authentication |
| `/api/stats/` | Dashboard summary stats (total purchases, shipments, purchased items) |
| `/api/change-password/` | Change the logged-in user's password |

## Project Structure

**Backend**

- purchases/ — core purchase/order logic; mock data generated with Faker.
- countries/ — country reference data (193 real countries, seeded with accurate continents and VAT rates).
- shipping/ — shipping-related models and logic; mock data generated with Faker.
- seeding/ — management commands for populating demo/test data.
- config/ — Django project settings, URLs, WSGI/ASGI entry points.

**Frontend** (`frontend/src/`)

- views/ — pages (Home, Countries, Purchases, Purchased Items, Shipping, Profile, Login, Logout).
- components/ — shared layout pieces (Header, Sidebar, Footer).
- router/ — route definitions.
- App.vue — page shell: header, collapsible sidebar (daisyUI drawer), content area, footer.

See [docs/data-model.md](docs/data-model.md) for the DB columns and how to change them.

## Observability

```bash
docker compose up
```

Spins up Prometheus (metrics), Grafana (dashboards), and Loki + Promtail (log aggregation) alongside the Django app. Grafana is available at `http://localhost:3000`; the pre-built "Django Observability" dashboard covers request rate, DB query rate, p95 latency, error rate, and live logs.

Django logs are written as structured JSON (via `python-json-logger`), so Loki queries can filter on fields like log level or status code with `| json` instead of grepping raw text.

A second "Business Metrics" dashboard queries `db.sqlite3` directly (via the `frser-sqlite-datasource` Grafana plugin) for application-level data — revenue and purchases per day, top countries/products, and more — alongside the infra-focused dashboard above.

## Status

🚧 Work in progress. Core features (auth, Countries/Purchases/Shipping Status tables, realistic seed data) are working. See the [Roadmap](../../wiki/Roadmap) in the Wiki for the current Done/Planned list.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.


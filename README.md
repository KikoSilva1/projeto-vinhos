# Wine Shop API

Flask backend for a wine shop. Ready to deploy on [Railway](https://railway.app).

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env
```

Create the DB and run migrations:

```bash
flask db init
flask db migrate -m "Initial schema"
flask db upgrade
```

Run locally:

```bash
flask run
# or with gunicorn: gunicorn wsgi:app --bind 0.0.0.0:5000
```

## API

- `GET /` — service info
- `GET /api/v1/health` — health check (for Railway)
- `GET /api/v1/wines` — list wines (query: `page`, `per_page`, `country`, `variety`)
- `GET /api/v1/wines/<id>` — get one wine
- `POST /api/v1/wines` — create wine (JSON body)
- `PATCH /api/v1/wines/<id>` — update wine
- `DELETE /api/v1/wines/<id>` — delete wine

## Deploy on Railway

1. Push this repo to GitHub and connect it in Railway.
2. Add a **PostgreSQL** plugin to the project (Railway sets `DATABASE_URL`).
3. Set variables (optional): `FLASK_ENV=production`, `SECRET_KEY=<random>`.
4. Railway will use the `Procfile` and bind to `$PORT`. No extra config needed.
5. Run migrations after first deploy: in Railway shell or via one-off:
   ```bash
   flask db upgrade
   ```
   Or add a **Release Command** in Railway: `flask db upgrade`.

## Project layout

```
app/
  __init__.py    # app factory
  config.py      # config by environment
  extensions.py  # db, migrate
  api/           # blueprints (health, wines)
  models/        # SQLAlchemy models (Wine)
wsgi.py          # gunicorn entry
Procfile         # Railway web process
```

# FastAPI Example App (SQL-free)

This is a minimal FastAPI scaffold inspired by the `fast-api-template` layout, simplified to exclude any SQL engine, RAG, or analytics components. It demonstrates a clean project structure with configuration, middleware, and basic routes.

## Structure

```
example_app/
  app.py
  config.py
  requirements.txt
  README.md
  routes/
    __init__.py
    health.py
    example.py
  middleware/
    __init__.py
    auth.py
    logging.py
  engine/
    __init__.py
    service.py
  utils/
    __init__.py
  tests/
    test_health.py
```

## Quickstart

1) Create and activate a virtual environment (optional but recommended).

2) Install dependencies:

```bash
pip install -r requirements.txt
```

3) Run the server:

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

4) Visit docs at `http://localhost:8000/docs`.

## Configuration

Environment variables are loaded from `.env` if present. See `config.py` for available settings:

- `APP_NAME` (default: `fastapi-example-app`)
- `FASTAPI_ENV` (default: `development`)
- `FASTAPI_DEBUG` (default: `True`)
- `PORT` (default: `8000`)
- `CORS_ALLOW_ORIGINS` (default: `*`, or comma-separated origins)

## Notes

- Middleware include a simple request logger and a no-op auth stub you can replace with real logic.
- The `engine/service.py` file contains a simple service abstraction for non-SQL business logic.



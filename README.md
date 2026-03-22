# faststreamlitproject

Repo: [LetsBuildsAI/faststreamlitproject](https://github.com/LetsBuildsAI/faststreamlitproject)

## Sample FastAPI module

The API lives under `src/faststreamlitproject/api/`:

- `main.py` — builds the `FastAPI` app and mounts routers
- `routers/health.py` — `GET /health`
- `routers/items.py` — `GET /items/{item_id}`, `POST /items`

Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) after you start the server.

## Setup

```bash
cd faststreamlitproject
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -e ".[dev]"
```

## Run the API

```bash
python -m faststreamlitproject
```

Or:

```bash
uvicorn faststreamlitproject.api.main:app --reload --host 127.0.0.1 --port 8000
```

Without editable install:

```bash
PYTHONPATH=src uvicorn faststreamlitproject.api.main:app --reload
```

## Tests

```bash
pytest
```

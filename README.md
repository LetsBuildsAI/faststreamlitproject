# faststreamlitproject

Repo: [LetsBuildsAI/faststreamlitproject](https://github.com/LetsBuildsAI/faststreamlitproject)

## Setup

```bash
cd faststreamlitproject
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e ".[dev]"
```

Use **`python -m pip`** instead of plain **`pip`** if your shell reports `command not found: pip` (common on macOS until the venv is active).

Requires **Python 3.8+**. Recent **Streamlit** releases may need **Python 3.9+**; if install fails on 3.8, upgrade Python or pin an older Streamlit in `pyproject.toml`.

## Sample Streamlit module (standalone under `src/`)

The Streamlit app is its **own package** next to the API: `src/streamlit_app/` (`app.py`, `health_client.py`).

From the repo root (with venv active and dependencies installed):

```bash
PYTHONPATH=src python -m streamlit run src/streamlit_app/app.py
```

Using `python -m streamlit` avoids needing a separate `streamlit` executable on `PATH`.

After `python -m pip install -e .`, open [http://localhost:8501](http://localhost:8501).

The **Check API /health** button calls the FastAPI server — start the API on port **8000** first (see below).

## Sample FastAPI module

The API lives under `src/faststreamlitproject/api/`:

- `main.py` — builds the `FastAPI` app and mounts routers
- `routers/health.py` — `GET /health`
- `routers/items.py` — `GET /items/{item_id}`, `POST /items`

Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) after you start the server.

## Run the API

```bash
python -m faststreamlitproject
```

Or:

```bash
uvicorn faststreamlitproject.api.main:app --reload --host 127.0.0.1 --port 8000
```

If `uvicorn` is not on `PATH`:

```bash
python -m uvicorn faststreamlitproject.api.main:app --reload --host 127.0.0.1 --port 8000
```

Without editable install:

```bash
PYTHONPATH=src python -m uvicorn faststreamlitproject.api.main:app --reload
```

## Tests

```bash
python -m pytest
```

## Troubleshooting

### `zsh: command not found: pip`

Use `python3 -m pip` (system) or, after activating `.venv`, `python -m pip install ...`.

### PyPI download errors (`nodename nor servname provided`, `HTTPSConnectionPool`)

Your machine cannot resolve or reach `files.pythonhosted.org` (DNS/network/VPN/firewall). Fix connectivity or DNS; `--trusted-host` does **not** fix hostname resolution failures.

### `command not found: pytest` / `uvicorn` / `streamlit`

Run them as modules: `python -m pytest`, `python -m uvicorn ...`, `python -m streamlit run ...`.

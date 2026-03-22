"""Small HTTP helper for the Streamlit app (stdlib only)."""

from __future__ import annotations

import json
from typing import Any, Dict, Optional
from urllib.error import URLError
from urllib.request import urlopen


def fetch_health(base_url: str, timeout_sec: float = 2.0) -> Optional[Dict[str, Any]]:
    url = base_url.rstrip("/") + "/health"
    try:
        with urlopen(url, timeout=timeout_sec) as resp:
            raw = resp.read().decode("utf-8")
        return json.loads(raw)
    except (URLError, OSError, ValueError, json.JSONDecodeError):
        return None

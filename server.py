"""ASGI entrypoint for Vercel. Streamlit Cloud and local runs still use app.py."""

import os
from pathlib import Path

if os.environ.get("VERCEL"):
    # Only /tmp is writable in a Vercel Function. Set before the app is imported.
    os.environ.setdefault("MOMENTUM_DATA_DIR", "/tmp/momentum-data")
    os.environ.setdefault("XDG_CACHE_HOME", "/tmp/cache")  # yfinance's cache

from streamlit.starlette import App

app = App(Path(__file__).resolve().parent / "app.py")

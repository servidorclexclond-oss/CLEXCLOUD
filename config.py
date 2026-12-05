import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("MTZ_APP_NAME", "MTZ SERVER")
API_KEY = os.getenv("MTZ_API_KEY", "")
DB_PATH = Path(os.getenv("MTZ_DB_PATH", "data/mtz_server.db"))
HOST = os.getenv("MTZ_HOST", "127.0.0.1")
PORT = int(os.getenv("MTZ_PORT", "8000"))

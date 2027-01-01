from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
DB_PATH = DATA_DIR / "osint.db"

SHERLOCK_TIMEOUT = int(os.getenv("SHERLOCK_TIMEOUT", "60"))
MAIGRET_TIMEOUT  = int(os.getenv("MAIGRET_TIMEOUT", "120"))

# Peru module (used later)
APISTED_API_KEY  = os.getenv("APISTED_API_KEY", "")
APISTED_BASE_URL = os.getenv("APISTED_BASE_URL", "https://api.apisted.com")
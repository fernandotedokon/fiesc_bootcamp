from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "best.pt"

DATA_DIR = BASE_DIR.parent / "data"
UPLOAD_DIR = BASE_DIR.parent / "uploads"

DATABASE_PATH = DATA_DIR / "results.db"

CONFIDENCE_THRESHOLD = 0.25

DATA_DIR.mkdir(exist_ok=True)
UPLOAD_DIR.mkdir(exist_ok=True)
from pathlib import Path

# 專案根目錄：my_project/
ROOT = Path(__file__).resolve().parents[1]

DATA_DIR      = ROOT / "data"
DATABASE_DIR  = DATA_DIR / "database"
MODEL_DIR     = DATA_DIR / "models"

SQLITE_PATH   = DATABASE_DIR / "microalgae.db"

def ensure_dirs():
    for d in [DATA_DIR, DATABASE_DIR, MODEL_DIR]:
        d.mkdir(parents=True, exist_ok=True)

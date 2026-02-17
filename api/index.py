import sys
from pathlib import Path

# Project root = .../my-portfolio-backend
ROOT = Path(__file__).resolve().parent.parent

# Add /backend to Python import path so "from app import app" works
sys.path.insert(0, str(ROOT / "backend"))

from app import app  # Flask app object from backend/app.py

"""Application configuration and environment loading."""
from pathlib import Path
import os
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

RESUME_DIR = Path(os.getenv("RESUME_DIR", "resumes")).expanduser()
if not RESUME_DIR.is_absolute():
    RESUME_DIR = (PROJECT_ROOT / RESUME_DIR).resolve()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()


def validate_configuration() -> None:
    """Fail with a useful message when required local configuration is missing."""
    if not OPENAI_API_KEY or OPENAI_API_KEY == "your_openai_api_key_here":
        raise RuntimeError(
            "OPENAI_API_KEY is not configured. Copy .env.example to .env and add your key."
        )
    if not RESUME_DIR.exists() or not RESUME_DIR.is_dir():
        raise FileNotFoundError(
            f"Resume folder not found: {RESUME_DIR}. Create it or set RESUME_DIR in .env."
        )

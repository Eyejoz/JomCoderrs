# Course backend configuration. Run from workbooks/course_backend after creating .env.
# Windows: py -m uvicorn main:app --reload. macOS: python3 -m uvicorn main:app --reload.
import os

from dotenv import load_dotenv
from fastapi import HTTPException

load_dotenv()


def required(name, legacy=None):
    value = os.getenv(name) or (os.getenv(legacy) if legacy else None)
    if not value:
        raise HTTPException(503, f"Missing server setting: {name}")
    return value


ORIGINS = os.getenv(
    "FRONTEND_ORIGIN",
    "http://localhost:5173,http://127.0.0.1:5500,http://localhost:5500",
).split(",")
CHAT_MODEL = os.getenv("GEMINI_CHAT_MODEL", "gemini-3.5-flash-lite")
EMBEDDING_MODEL = os.getenv("GEMINI_EMBEDDING_MODEL", "gemini-embedding-2")
BUCKET = os.getenv("SUPABASE_STORAGE_BUCKET", "course-images")

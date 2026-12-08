import os
from io import BytesIO
from uuid import uuid4

from PIL import Image, UnidentifiedImageError
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()
app = FastAPI(title="Chapter 17 local storage lab")
LIMIT = 5 * 1024 * 1024


def storage():
    return create_client(
        os.environ["SUPABASE_URL"],
        os.environ["SUPABASE_SECRET_KEY"],
    ).storage.from_("post-images")


def within_limit(size: int) -> bool:
    """Exercise 1: accept one byte through exactly 5 MiB."""
    return 0 < size <= LIMIT


def path_to_cleanup(old_path: str | None, new_path: str | None) -> str | None:
    """Exercise 2: return old path for cleanup only when it differs from the new path."""
    if old_path and old_path != new_path:
        return old_path
    return None


def validated_extension(raw: bytes) -> str:
    try:
        with Image.open(BytesIO(raw)) as image:
            image.verify()
            kind = image.format
    except (UnidentifiedImageError, OSError) as error:
        raise HTTPException(422, "Choose a valid image") from error
    extension = {"PNG": "png", "JPEG": "jpg", "WEBP": "webp"}.get(kind)
    if extension is None:
        raise HTTPException(422, "Unsupported image format")
    return extension


@app.post("/inspect")
async def inspect(title: str = Form(), image: UploadFile = File()):
    raw = await image.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise HTTPException(413, "Image is too large")
    return {"title": title.strip(), "bytes": len(raw)}


@app.post("/upload")
async def upload(image: UploadFile = File()):
    raw = await image.read(LIMIT + 1)
    if not within_limit(len(raw)):
        raise HTTPException(413, "Image is too large")
    extension = validated_extension(raw)
    path = f"lesson/{uuid4()}.{extension}"
    mime = "jpeg" if extension == "jpg" else extension
    storage().upload(path, raw, {"content-type": f"image/{mime}"})
    return {"path": path, "url": storage().get_public_url(path)}


@app.delete("/image", status_code=200)
def remove(path: str):
    if not path.startswith("lesson/") or ".." in path:
        raise HTTPException(422, "Only lesson objects are allowed")
    storage().remove([path])
    return {"removed": path}


@app.post("/cleanup-decision")
def cleanup_decision(old_path: str | None = None, new_path: str | None = None):
    """Small helper to exercise the replacement cleanup decision."""
    return {"cleanup": path_to_cleanup(old_path, new_path)}

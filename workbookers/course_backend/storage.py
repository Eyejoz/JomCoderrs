# Chapter 17: bounded image validation and private server-side storage operations.
from io import BytesIO
from uuid import uuid4

from PIL import Image, UnidentifiedImageError
from fastapi import HTTPException
from supabase import create_client

from config import required, BUCKET

LIMIT = 5 * 1024 * 1024


def storage():
    client = create_client(
        required("SUPABASE_URL"),
        required("SUPABASE_SECRET_KEY", "SUPABASE_SERVICE_ROLE_KEY"),
    )
    return client.storage.from_(BUCKET)


async def store_image(image, user_id):
    if image is None or not image.filename:
        return None
    raw = await image.read(LIMIT + 1)
    if not raw or len(raw) > LIMIT:
        raise HTTPException(413, "Image must contain 1 byte through 5 MiB")
    try:
        with Image.open(BytesIO(raw)) as decoded:
            decoded.verify()
            extension = {"PNG": "png", "JPEG": "jpg", "WEBP": "webp"}.get(
                decoded.format
            )
    except (UnidentifiedImageError, OSError) as error:
        raise HTTPException(422, "Invalid image") from error
    if extension is None:
        raise HTTPException(422, "Use PNG, JPEG or WebP")
    path = f"{user_id}/{uuid4()}.{extension}"
    mime = "jpeg" if extension == "jpg" else extension
    storage().upload(path, raw, {"content-type": f"image/{mime}"})
    return path


def image_url(path):
    return storage().get_public_url(path) if path else None


def remove_image(path):
    if path:
        storage().remove([path])


def cleanup(path):
    try:
        remove_image(path)
    except Exception:
        pass  # A cleanup failure must not hide the original error or a committed save.

# Final course backend, completed through Chapter 17.
# Start from this folder: Windows py -m uvicorn main:app --reload --port 8000.
# macOS python3 -m uvicorn main:app --reload --port 8000. Open /docs, then use Authorize.
from uuid import UUID

from fastapi import FastAPI, Depends, Form, File, UploadFile, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware

from auth import Credentials, current_user, signup, login
from config import ORIGINS
from storage import store_image
import posts

app = FastAPI(title="JomCode course backend")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in ORIGINS],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)


@app.get("/health")
def health():
    return {"ok": True}


app.post("/signup")(signup)
app.post("/login")(login)
app.get("/posts")(posts.list_posts)
app.get("/posts/{post_id}")(posts.get_post)


@app.get("/me")
def me(user_id: UUID = Depends(current_user)):
    return {"id": str(user_id)}


@app.post("/posts", status_code=201)
async def create(
    title: str = Form(),
    body: str = Form(),
    image: UploadFile | None = File(None),
    user_id: UUID = Depends(current_user),
):
    title, body = posts.validate_text(title, body)
    path = await store_image(image, user_id)
    return posts.save(None, user_id, title, body, path)


@app.put("/posts/{post_id}")
async def update(
    post_id: int,
    title: str = Form(),
    body: str = Form(),
    remove_existing_image: bool = Form(False),
    image: UploadFile | None = File(None),
    user_id: UUID = Depends(current_user),
):
    title, body = posts.validate_text(title, body)
    if image and image.filename and remove_existing_image:
        raise HTTPException(422, "Choose replacement or removal, not both")
    path = await store_image(image, user_id)
    return posts.save(post_id, user_id, title, body, path, remove_existing_image)


@app.delete("/posts/{post_id}", status_code=204)
def delete(post_id: int, user_id: UUID = Depends(current_user)):
    posts.delete_post(post_id, user_id)
    return Response(status_code=204)

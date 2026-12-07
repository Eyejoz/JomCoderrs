from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="JomCode Chapter 14")


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/posts/{post_id}")
def read_post(post_id: int, preview: bool = False):
    return {"id": post_id, "preview": preview}


class PostInput(BaseModel):
    title: str = Field(min_length=1, max_length=160)
    body: str = Field(min_length=1, max_length=20000)


@app.post("/posts", status_code=201)
def create_post(payload: PostInput):
    return {"id": 1, **payload.model_dump()}


@app.get("/missing")
def missing():
    raise HTTPException(404, "Post not found")

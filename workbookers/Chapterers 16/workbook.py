import os
from uuid import UUID
from typing import Annotated

from dotenv import load_dotenv
from supabase import create_client
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

load_dotenv()
app = FastAPI(title="Chapter 16 authentication lab")
bearer = HTTPBearer(auto_error=False)


def client():
    return create_client(
        os.environ["SUPABASE_URL"],
        os.environ["SUPABASE_PUBLISHABLE_KEY"],
    )


class Credentials(BaseModel):
    email: str
    password: str


def can_edit(viewer_id: UUID | None, author_id: UUID) -> bool:
    """Exercise 2: pure ownership decision, independent of the SDK."""
    if viewer_id is None:
        return False
    return viewer_id == author_id


@app.post("/signup")
def signup(payload: Credentials):
    try:
        result = client().auth.sign_up(payload.model_dump())
        return {
            "user_id": str(result.user.id),
            "confirmation_required": result.session is None,
        }
    except Exception as error:
        raise HTTPException(400, "Signup failed; inspect Supabase settings") from error


@app.post("/login")
def login(payload: Credentials):
    try:
        session = client().auth.sign_in_with_password(payload.model_dump()).session
        if session is None:
            raise ValueError("No session")
        return {"access_token": session.access_token}
    except Exception as error:
        raise HTTPException(401, "Sign in failed") from error


def current_user(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
):
    if credentials is None:
        raise HTTPException(401, "Sign in to continue")
    try:
        user = client().auth.get_user(credentials.credentials).user
        return UUID(str(user.id))
    except Exception as error:
        raise HTTPException(401, "Invalid or expired session") from error


@app.get("/me")
def me(user_id: UUID = Depends(current_user)):
    # Exercise 1: identity endpoint
    return {"id": str(user_id)}


@app.get("/owned/{author_id}")
def owned(author_id: UUID, user_id: UUID = Depends(current_user)):
    if user_id != author_id:
        raise HTTPException(403, "You can only edit your own posts")
    return {"allowed": True}


@app.get("/permission/{author_id}")
def permission(
    author_id: UUID,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)] = None,
):
    """Optional demo of can_edit for anonymous / owner / other-user cases."""
    viewer = None
    if credentials is not None:
        try:
            viewer = current_user(credentials)
        except HTTPException:
            viewer = None
    return {"allowed": can_edit(viewer, author_id)}

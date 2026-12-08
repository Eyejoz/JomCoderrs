# Chapter 16: publishable application key plus verified user access token.
# New key names are primary. Legacy aliases are explicit compatibility fallbacks.
from uuid import UUID

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from supabase import create_client

from config import required

bearer = HTTPBearer(auto_error=False)


class Credentials(BaseModel):
    email: str
    password: str


def public_client():
    return create_client(
        required("SUPABASE_URL"),
        required("SUPABASE_PUBLISHABLE_KEY", "SUPABASE_ANON_KEY"),
    )


def current_user(credentials=Depends(bearer)):
    if credentials is None:
        raise HTTPException(401, "Sign in to continue")
    try:
        user = public_client().auth.get_user(credentials.credentials).user
        return UUID(str(user.id))
    except Exception as error:
        raise HTTPException(401, "Invalid or expired session") from error


def signup(payload: Credentials):
    try:
        result = public_client().auth.sign_up(payload.model_dump())
        return {
            "user_id": str(result.user.id),
            "confirmation_required": result.session is None,
        }
    except Exception as error:
        detail = str(error) or "Signup failed; inspect the Supabase settings"
        raise HTTPException(400, detail) from error


def login(payload: Credentials):
    try:
        result = public_client().auth.sign_in_with_password(payload.model_dump())
        if result.session is None:
            raise ValueError("No session")
        return {"access_token": result.session.access_token}
    except Exception as error:
        detail = str(error) or "Sign in failed"
        raise HTTPException(401, detail) from error


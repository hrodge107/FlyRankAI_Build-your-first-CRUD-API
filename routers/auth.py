from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from auth_deps import get_current_user
from auth_errors import AuthError
from supabase_client import supabase

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)


class Credentials(BaseModel):
    # Optional fields let us answer 400 ourselves instead of FastAPI's 422
    email: str | None = None
    password: str | None = None


def validate(credentials: Credentials):
    if not credentials.email or not credentials.password:
        raise AuthError(400, "Email and password are required")


@router.post("/signup", status_code=201)
def signup(credentials: Credentials):
    validate(credentials)
    result = supabase.auth.sign_up({
        "email": credentials.email,
        "password": credentials.password,
    })
    return {"user": result.user}


@router.post("/login")
def login(credentials: Credentials):
    validate(credentials)
    try:
        result = supabase.auth.sign_in_with_password({
            "email": credentials.email,
            "password": credentials.password,
        })
    except Exception:
        raise AuthError(401, "Invalid login credentials") from None
    return {
        "access_token": result.session.access_token,
        "refresh_token": result.session.refresh_token,
        "token_type": "bearer",
    }


@router.post("/logout", status_code=204)
def logout(user=Depends(get_current_user)):
    supabase.auth.sign_out()
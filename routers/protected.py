from fastapi import APIRouter, Header

from auth_errors import AuthError
from supabase_client import supabase

router = APIRouter(tags=["protected"])


@router.get("/public/info")
def publicInfo():
    return {"message": "Welcome stranger! This info is public."}


@router.get("/protected/profile")
def profile(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise AuthError(401, "Access token required")
    token = authorization.removeprefix("Bearer ").strip()
    if not token:
        raise AuthError(401, "Access token required")

    try:
        result = supabase.auth.get_user(token)   # real network call to Supabase
    except Exception:
        raise AuthError(401, "Invalid or expired token") from None
    if result.user is None:
        raise AuthError(401, "Invalid or expired token")

    user = result.user
    return {"id": user.id, "email": user.email, "created_at": user.created_at}

from fastapi import APIRouter, Depends

from auth_deps import get_current_user

router = APIRouter(tags=["protected"])


@router.get("/public/info")
def publicInfo():
    return {"message": "Welcome stranger! This info is public."}


@router.get("/protected/profile")
def profile(user=Depends(get_current_user)):
    return {"id": user.id, "email": user.email, "created_at": user.created_at}


@router.get("/protected/dashboard")
def dashboard(user=Depends(get_current_user)):
    return {"message": f"Welcome back, {user.email}. This is your dashboard."}

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["auth"])

class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

@router.post("/login", response_model=AuthResponse)
async def login():
    # Return a dummy token for local testing without full auth
    return AuthResponse(access_token="dummy-jwt-token")

@router.post("/register")
async def register():
    return {"message": "User registered"}

@router.post("/refresh", response_model=AuthResponse)
async def refresh():
    return AuthResponse(access_token="dummy-jwt-token")

@router.post("/logout")
async def logout():
    return {"message": "Logged out"}

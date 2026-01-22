from fastapi import APIRouter, status
from server.services.auth_service import AuthService
from server.schemas.auth_schema import AuthUser, AuthLogin, AuthResponse, RefreshRequest 

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register(user: AuthUser):
    user = await AuthService.create_user(user)
    return user

@router.post("/login", response_model=AuthResponse, status_code=status.HTTP_200_OK)
async def login(user: AuthLogin):
    user = await AuthService.login_user(user)
    return user

@router.post("/refresh")
async def refresh(data: RefreshRequest):
    access = await AuthService.refresh_access_token(data.refresh_token)
    return {"access_token": access}


@router.post("/logout")
async def logout(data: RefreshRequest):
    await AuthService.logout(data.refresh_token)
    return {"status": "ok"}
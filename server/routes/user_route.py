from fastapi import APIRouter, status, Depends
from server.services.user_service import UserService
from server.schemas.user_schema import UserStats, WorkoutSettings, UserResponse
from server.dependencies.auth_dependency import get_current_user
from server.models import User

router = APIRouter(prefix="/user", tags=["User"])

@router.post("/onboarding/stats", status_code=status.HTTP_200_OK)
async def save_stats(data: UserStats, user: User = Depends(get_current_user)):
    await UserService.save_stats(data, user)
    return {"status": "ok"}

@router.post("/onboarding/settings", status_code=status.HTTP_200_OK)
async def save_settings(data: WorkoutSettings, user: User = Depends(get_current_user)):
    await UserService.save_settings(data, user)
    return {"status": "ok"}

@router.get("/me", response_model=UserResponse, status_code=status.HTTP_200_OK)
def get_user(user: User = Depends(get_current_user)) -> UserResponse:
    return UserResponse.model_validate(user)

# @router.put("/user")
# def update_user(data: UserRegister):
#     pass

# @router.put("/user/weight")
# def update_weight(data: UserRegister):
#     pass

# @router.delete("/user")
# def delete_user(data: UserRegister):
#     pass
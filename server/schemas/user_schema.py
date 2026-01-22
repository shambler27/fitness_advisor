from pydantic import BaseModel, Field
from typing import Optional
from beanie import PydanticObjectId 
from server.domain.enums import (
    Gender,
    Goal,
    ActivityLevel,
    ExperienceLevel,
    EquipmentType,
    ProfileStatus
)

class UserStats(BaseModel):
    weight: float = Field(..., gt=30)
    height: float = Field(..., gt=100)
    age: int = Field(..., gt=14)
    gender: Gender

class WorkoutSettings(BaseModel):
    goal: Goal
    activity_level: ActivityLevel
    experience: ExperienceLevel
    equipment: EquipmentType
    days_per_week: int = Field(..., ge=2, le=6)

class CalorieTargets(BaseModel):
    bmr: int
    tdee: int
    target_calories: int
    
    target_protein_g: float
    target_fat_g: float
    target_carbs_g: float
    
    target_protein_percent: int
    target_fat_percent: int
    target_carbs_percent: int

class UserResponse(BaseModel):
    id: PydanticObjectId
    email: str
    username: str

    profile_status: ProfileStatus

    stats: Optional[UserStats]
    settings: Optional[WorkoutSettings]
    targets: Optional[CalorieTargets]

    current_program_id: Optional[str]

    class Config:
        from_attributes = True
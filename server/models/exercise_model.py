from beanie import Document
from pydantic import Field
from typing import List, Optional
from server.domain.enums import ExerciseEquipment, MuscleGroup, MovementType

class Exercise(Document):
    name: str
    
    equipment: ExerciseEquipment
    primary_muscle: MuscleGroup
    movement_type: MovementType
    difficulty: int = Field(..., ge=1, le=3)
    
    description: Optional[str] = None
    secondary_muscles: List[MuscleGroup] = Field(default_factory=list)
    
    class Settings:
        name = "exercises"
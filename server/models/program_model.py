from beanie import Document
from pydantic import BaseModel
from typing import List, Optional


class SetSchemeEmbed(BaseModel):
    type: str
    reps: int
    count: int

class ExerciseEmbed(BaseModel):
    exercise_id: str
    name: str
    description: Optional[str] = None
    target_muscle: str
    equipment: str

class ProgramExerciseEmbed(BaseModel):
    exercise_data: ExerciseEmbed
    schemes: List[SetSchemeEmbed]
    notes: Optional[str] = None

class ProgramDayEmbed(BaseModel):
    name: str
    order: int
    exercises: List[ProgramExerciseEmbed]

class ProgramDocument(Document):
    user_id: str
    name: str
    days: List[ProgramDayEmbed]
    created_at: Optional[str] = None
    
    class Settings:
        name = "programs"
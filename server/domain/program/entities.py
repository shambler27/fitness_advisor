from dataclasses import dataclass
from typing import List, Optional
from server.domain.enums import (
    MuscleGroup, 
    MovementType, 
    ExerciseEquipment, 
    SetType
)

@dataclass
class SetScheme:
    type: SetType
    reps: int
    count: int

@dataclass
class ExerciseSnapshot:
    id: str
    name: str
    primary_muscle: MuscleGroup
    movement_type: MovementType
    equipment: ExerciseEquipment
    difficulty: int
    description: Optional[str] = None

@dataclass
class ScheduledExercise:
    exercise: ExerciseSnapshot
    set_schemes: List[SetScheme]
    notes: Optional[str] = None

@dataclass
class TrainingDay:
    name: str
    order: int
    exercises: List[ScheduledExercise]

@dataclass
class TrainingProgram:
    user_id: str
    name: str
    days: List[TrainingDay]
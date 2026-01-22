from dataclasses import dataclass
from typing import List, Dict
from server.domain.enums import SplitType, MuscleGroup, MovementType

@dataclass
class SlotRule:
    muscle: MuscleGroup
    movement: MovementType
    count: int = 1 

FULL_BODY_A = [
    SlotRule(MuscleGroup.LEGS, MovementType.SQUAT),
    SlotRule(MuscleGroup.CHEST, MovementType.PUSH),
    SlotRule(MuscleGroup.BACK, MovementType.PULL),
    SlotRule(MuscleGroup.SHOULDERS, MovementType.PUSH), 
    SlotRule(MuscleGroup.ABS, MovementType.PLANK)
]

FULL_BODY_B = [
    SlotRule(MuscleGroup.LEGS, MovementType.HINGE),
    SlotRule(MuscleGroup.BACK, MovementType.PULL),
    SlotRule(MuscleGroup.CHEST, MovementType.PUSH),
    SlotRule(MuscleGroup.TRICEPS, MovementType.ISOLATION),
    SlotRule(MuscleGroup.BICEPS, MovementType.ISOLATION)
]

UPPER_DAY = [
    SlotRule(MuscleGroup.CHEST, MovementType.PUSH),
    SlotRule(MuscleGroup.BACK, MovementType.PULL),
    SlotRule(MuscleGroup.SHOULDERS, MovementType.PUSH),
    SlotRule(MuscleGroup.BICEPS, MovementType.ISOLATION),
    SlotRule(MuscleGroup.TRICEPS, MovementType.ISOLATION)
]

LOWER_DAY = [
    SlotRule(MuscleGroup.LEGS, MovementType.SQUAT),
    SlotRule(MuscleGroup.LEGS, MovementType.HINGE),
    SlotRule(MuscleGroup.LEGS, MovementType.ISOLATION),
    SlotRule(MuscleGroup.ABS, MovementType.PLANK),
    SlotRule(MuscleGroup.CARDIO, MovementType.CARDIO)
]

PUSH_DAY = [
    SlotRule(MuscleGroup.CHEST, MovementType.PUSH),
    SlotRule(MuscleGroup.SHOULDERS, MovementType.PUSH),
    SlotRule(MuscleGroup.TRICEPS, MovementType.ISOLATION),
    SlotRule(MuscleGroup.CHEST, MovementType.ISOLATION)
]

PULL_DAY = [
    SlotRule(MuscleGroup.BACK, MovementType.PULL),
    SlotRule(MuscleGroup.BACK, MovementType.PULL),
    SlotRule(MuscleGroup.BICEPS, MovementType.ISOLATION),
    SlotRule(MuscleGroup.SHOULDERS, MovementType.ISOLATION)
]

LEGS_DAY = [
    SlotRule(MuscleGroup.LEGS, MovementType.SQUAT),
    SlotRule(MuscleGroup.LEGS, MovementType.HINGE),
    SlotRule(MuscleGroup.LEGS, MovementType.ISOLATION),
    SlotRule(MuscleGroup.ABS, MovementType.PLANK)
]

CARDIO_MIX = [
    SlotRule(MuscleGroup.CARDIO, MovementType.CARDIO),
    SlotRule(MuscleGroup.ABS, MovementType.PLANK),
    SlotRule(MuscleGroup.LEGS, MovementType.SQUAT),
    SlotRule(MuscleGroup.CARDIO, MovementType.CARDIO)
]

TEMPLATES: Dict[SplitType, List[List[SlotRule]]] = {
    SplitType.FULL_BODY: [FULL_BODY_A, FULL_BODY_B],
    
    SplitType.UPPER_LOWER: [UPPER_DAY, LOWER_DAY],
    
    SplitType.PUSH_PULL_LEGS: [PUSH_DAY, PULL_DAY, LEGS_DAY],
    
    SplitType.CARDIO_FOCUSED: [CARDIO_MIX]
}

def get_template(split_type: SplitType) -> List[List[SlotRule]]:
    return TEMPLATES.get(split_type, [])
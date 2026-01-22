from server.domain.enums import Goal, SetType
from server.domain.program.entities import SetScheme
from typing import List

def calculate_volume(goal: Goal) -> List[SetScheme]:
    
    if goal == Goal.LOSE_WEIGHT:
        return [
            SetScheme(type=SetType.WARMUP, reps=15, count=1),
            SetScheme(type=SetType.WORKING, reps=15, count=3)
        ]

    elif goal == Goal.MAINTAIN:
        return [
            SetScheme(type=SetType.WARMUP, reps=12, count=1),
            SetScheme(type=SetType.WORKING, reps=12, count=3)
        ]

    elif goal == Goal.GAIN_MUSCLE:
        return [
            SetScheme(type=SetType.WARMUP, reps=12, count=1), 
            SetScheme(type=SetType.WORKING, reps=10, count=3),
            SetScheme(type=SetType.DROPSET, reps=12, count=1)
        ]

    return [
        SetScheme(type=SetType.WARMUP, reps=12, count=1),
        SetScheme(type=SetType.WORKING, reps=12, count=3)
    ]
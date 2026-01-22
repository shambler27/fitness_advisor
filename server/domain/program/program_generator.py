import random
from typing import List, Optional
from itertools import cycle

from server.domain.program.entities import (
    TrainingProgram, 
    TrainingDay, 
    ScheduledExercise, 
    ExerciseSnapshot, 
    SetScheme
)
from server.domain.enums import (
    ExperienceLevel, 
    ExerciseEquipment, 
    SplitType,
    EquipmentType
)
from server.domain.program.templates import get_template, SlotRule
from server.domain.program.rules import calculate_volume

class WorkoutGenerator:
    def generate(
        self,
        settings,
        user_id: str,
        available_exercises: List[ExerciseSnapshot],
        split_type: SplitType,
        duration_weeks: int = 4
    ) -> TrainingProgram:
        
        valid_exercises = self._filter_exercises(settings, available_exercises)
        
        if not valid_exercises:
             print("Warning: No exercises found for this user criteria!") 

        template_microcycle = get_template(split_type)
        if not template_microcycle:
            template_microcycle = get_template(SplitType.FULL_BODY)

        set_scheme: List[SetScheme] = calculate_volume(settings.goal)

        program_days: List[TrainingDay] = []
        
        days_per_week = getattr(settings, "days_per_week", 3)
        
        template_iterator = cycle(template_microcycle)

        current_workout_number = 1
        
        for week in range(1, duration_weeks + 1):
            for day_in_week in range(1, days_per_week + 1):
                
                days_slots = next(template_iterator)
                
                day_exercises = []
                for slot in days_slots:
                    match = self._pick_exercise(slot, valid_exercises)
                    if match:
                        scheduled = ScheduledExercise(
                            exercise=match,
                            set_schemes=set_scheme,
                        )
                        day_exercises.append(scheduled)
                
                t_day = TrainingDay(
                    name=f"Week {week} - Day {day_in_week}",
                    order=current_workout_number,
                    exercises=day_exercises
                )
                program_days.append(t_day)
                current_workout_number += 1

        return TrainingProgram(
            user_id=str(user_id),
            name=f"{split_type.value.replace('_', ' ').title()} Program",
            days=program_days
        )

    def _filter_exercises(self, settings, exercises: List[ExerciseSnapshot]) -> List[ExerciseSnapshot]:
        candidates = []
        for ex in exercises:
            if not self._is_equipment_compatible(settings.equipment, ex.equipment):
                continue
            
            if settings.experience == ExperienceLevel.BEGINNER and ex.difficulty > 1:
                continue
                
            candidates.append(ex)
        return candidates

    def _is_equipment_compatible(self, user_eq: EquipmentType, ex_eq: ExerciseEquipment) -> bool:
        if user_eq == EquipmentType.GYM:
            return True
            
        if ex_eq == ExerciseEquipment.NONE:
            return True
            
        if user_eq == EquipmentType.HOME_NO_GEAR:
            return ex_eq == ExerciseEquipment.NONE
            
        if user_eq == EquipmentType.HOME_WITH_GEAR:
            return ex_eq in [ExerciseEquipment.NONE, ExerciseEquipment.DUMBBELL]
            
        return False

    def _pick_exercise(self, slot: SlotRule, exercises: List[ExerciseSnapshot]) -> Optional[ExerciseSnapshot]:
        matches = [
            ex for ex in exercises 
            if ex.primary_muscle == slot.muscle and ex.movement_type == slot.movement
        ]
        
        if not matches:
            return None 
            
        return random.choice(matches)
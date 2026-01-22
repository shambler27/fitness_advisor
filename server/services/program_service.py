from typing import Optional
from datetime import datetime

# Импорты БД
from server.models import (
    User, 
    Exercise, 
    ProgramDocument,
    ProgramDayEmbed,
    ProgramExerciseEmbed,
    ExerciseEmbed,
    SetSchemeEmbed
)

# Импорты Домена
from server.domain.program.program_generator import WorkoutGenerator
from server.domain.program.entities import ExerciseSnapshot, TrainingProgram
from server.schemas.user_schema import WorkoutSettings
from server.domain.enums import SplitType


class ProgramService:

    generator = WorkoutGenerator()

    @staticmethod
    async def generate_program(user: User, settings: WorkoutSettings) -> ProgramDocument:
        # 2. Получаем ВСЕ упражнения из базы
        # (Beanie метод .find_all().to_list())
        db_exercises = await Exercise.find_all().to_list()
        
        # 3. Превращаем DB Exercises в Domain Snapshots
        # Это нужно, чтобы генератор работал с чистыми данными
        available_snapshots = [
            ExerciseSnapshot(
                id=str(ex.id),
                name=ex.name,
                primary_muscle=ex.primary_muscle,
                movement_type=ex.movement_type,
                equipment=ex.equipment,
                difficulty=ex.difficulty,
                description=ex.description,
            )
            for ex in db_exercises
        ]

        # 4. Определяем сплит (логика выбора стратегии)
        # Если юзер готов заниматься 4+ дня -> Upper/Lower, иначе Full Body
        days_available = getattr(settings, "days_per_week", 3)
        split = ProgramService._determine_split_type(days_available)

        # 5. ЗАПУСК ГЕНЕРАТОРА (Чистая бизнес-логика)
        domain_program: TrainingProgram = ProgramService.generator.generate(
            settings=settings,        # <--- Передаем объект настроек
            user_id=str(user.id),     # <--- Передаем ID юзера
            available_exercises=available_snapshots,
            split_type=split,
            duration_weeks=4
        )

        # 6. Маппинг обратно: Domain Program -> DB Document
        # Нам нужно сохранить результат в Mongo
        
        program_doc_days = []
        for day in domain_program.days:
            
            doc_exercises = []
            for scheduled in day.exercises:
                # Конвертируем сеты
                doc_schemes = [
                    SetSchemeEmbed(
                        type=s.type.value, # Enum -> str
                        reps=s.reps,
                        count=s.count
                    ) for s in scheduled.set_schemes
                ]
                
                # Конвертируем упражнение (Слепок)
                doc_ex_data = ExerciseEmbed(
                    exercise_id=scheduled.exercise.id,
                    name=scheduled.exercise.name,
                    target_muscle=scheduled.exercise.primary_muscle.value,
                    equipment=scheduled.exercise.equipment.value,
                    description=scheduled.exercise.description
                )
                
                doc_exercises.append(ProgramExerciseEmbed(
                    exercise_data=doc_ex_data,
                    schemes=doc_schemes
                ))
            
            program_doc_days.append(ProgramDayEmbed(
                name=day.name,
                order=day.order,
                exercises=doc_exercises
            ))

        # 7. Создаем и сохраняем документ
        # Сначала удаляем старую программу (если нужно только одну активную)
        await ProgramDocument.find(ProgramDocument.user_id == user.id).delete()

        new_program = ProgramDocument(
            user_id=str(user.id),
            name=domain_program.name,
            days=program_doc_days,
            created_at=datetime.utcnow().isoformat()
        )
        
        await new_program.insert()
        return new_program
    
    @staticmethod
    async def get_active_program(user: User) -> Optional[ProgramDocument]:
        return await ProgramDocument.find_one(ProgramDocument.user_id == str(user.id))

    @staticmethod
    def _determine_split_type(days: int) -> SplitType:
        if days <= 3:
            return SplitType.FULL_BODY
        if days == 4:
            return SplitType.UPPER_LOWER
        if days >= 5:
            return SplitType.PUSH_PULL_LEGS
        return SplitType.FULL_BODY

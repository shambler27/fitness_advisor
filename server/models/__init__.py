from server.models.user_model import User
from server.models.refresh_token_model import RefreshToken
from server.models.exercise_model import Exercise
from server.models.program_model import (
    ProgramDocument,
    ProgramDayEmbed,
    ProgramExerciseEmbed,
    ExerciseEmbed,
    SetSchemeEmbed
)

User.model_rebuild()
if hasattr(ProgramDocument, "model_rebuild"):
    ProgramDocument.model_rebuild()

__all__ = [
    "ProgramDocument",
    "ProgramDayEmbed",
    "ProgramExerciseEmbed",
    "ExerciseEmbed",
    "SetSchemeEmbed",
    "User",
    "Exercise"
]
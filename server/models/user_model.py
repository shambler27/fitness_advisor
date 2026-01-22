from beanie import Document, Link
from pydantic import Field
from datetime import datetime, timezone
from typing import Optional, TYPE_CHECKING
from server.schemas.user_schema import UserStats, WorkoutSettings, CalorieTargets
from server.domain.enums import ProfileStatus

if TYPE_CHECKING:
    from server.models.program_model import ProgramDocument

class User(Document):
    username: str
    email: str
    hashed_password: str
    profile_status: ProfileStatus = ProfileStatus.NEW
    
    stats: Optional[UserStats] = None
    settings: Optional[WorkoutSettings] = None
    targets: Optional[CalorieTargets] = None

    current_program_id: Optional[Link["ProgramDocument"]] = None
    last_login: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    
    class Settings:
        name = "users"
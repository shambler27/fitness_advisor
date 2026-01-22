from beanie import Document
from datetime import datetime
from beanie import PydanticObjectId

class RefreshToken(Document):
    user_id: PydanticObjectId
    token: str
    expires_at: datetime
    revoked: bool = False

    class Settings:
        name = "refresh_tokens"
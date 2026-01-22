from pydantic import BaseModel, EmailStr
from beanie import PydanticObjectId

class AuthUser(BaseModel):
    username: str
    email: EmailStr
    password: str

class AuthLogin(BaseModel):
    email: EmailStr
    password: str

class AuthResponse(BaseModel):
    id: PydanticObjectId
    username: str
    access_token: str
    refresh_token: str

class RefreshRequest(BaseModel):
    refresh_token: str
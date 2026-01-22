from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone

from server.models import User
from server.models import RefreshToken
from server.schemas.auth_schema import AuthUser, AuthLogin, AuthResponse
from server.utils.exception_util import UserAlreadyExists, InvalidLoginCredentials, InvalidRefreshToken
from server.utils.auth_util import create_access_token, create_refresh_token

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class AuthService:
    @staticmethod
    async def create_user(data: AuthUser) -> AuthResponse:
        existing_user = await User.find_one(User.email == data.email)
        if existing_user:
            raise UserAlreadyExists()

        hashed_pw = pwd_context.hash(data.password)
        new_user = User(
            username = data.username,
            email = data.email,
            hashed_password = hashed_pw
        )
        await new_user.create()
        
        access_token = create_access_token(str(new_user.id))
        refresh_token = create_refresh_token()

        await RefreshToken(
            user_id = new_user.id,
            token = refresh_token,
            expires_at = datetime.now(timezone.utc) + timedelta(days=7),
        ).insert()

        return AuthResponse(
            id = new_user.id,
            username = new_user.username,
            access_token = access_token,
            refresh_token = refresh_token
        )

    @staticmethod
    async def login_user(user_data: AuthLogin) -> AuthResponse:
        user = await User.find_one(User.email == user_data.email)
        if not user:
            raise InvalidLoginCredentials()
        
        if not pwd_context.verify(user_data.password, user.hashed_password):
            raise InvalidLoginCredentials()
        
        access_token = create_access_token(str(user.id))
        refresh_token = create_refresh_token()

        await RefreshToken(
            user_id = user.id,
            token = refresh_token,
            expires_at = datetime.now(timezone.utc) + timedelta(days=7),
        ).insert()

        await user.set({User.last_login: datetime.now(timezone.utc)})

        return AuthResponse(
            id = user.id,
            username = user.username,
            access_token = access_token,
            refresh_token = refresh_token
        )
    
    @staticmethod
    async def refresh_access_token(refresh_token: str) -> str:
        token = await RefreshToken.find_one(
            RefreshToken.token == refresh_token,
            RefreshToken.revoked == False
        )

        if not token:
             raise InvalidRefreshToken()
             
        token_expires = token.expires_at

        if token_expires.tzinfo is None:
            token_expires = token_expires.replace(tzinfo=timezone.utc)
            
        if token_expires < datetime.now(timezone.utc):
            raise InvalidRefreshToken()

        return create_access_token(str(token.user_id))

    @staticmethod
    async def logout(refresh_token: str):
        token = await RefreshToken.find_one(RefreshToken.token == refresh_token)
        if token:
            token.revoked = True
            await token.save()
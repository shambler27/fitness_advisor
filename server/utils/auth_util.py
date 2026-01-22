from datetime import datetime, timedelta, timezone
from server.utils.exception_util import InvalidTokenType, InvalidToken, TokenExpired, InvalidTokenPayload
import jwt
import os
import secrets

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

def create_access_token(user_id):  
    expire = datetime.now(timezone.utc) + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode = {"exp": expire, "type": "access", "sub": str(user_id)} 
    access_token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return access_token

def decode_access_token(token: str) -> str:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        if payload.get("type") != "access":
            raise InvalidTokenType()

        user_id = payload.get("sub")
        if not user_id:
            raise InvalidTokenPayload()
        return user_id
    
    except jwt.ExpiredSignatureError:
        raise TokenExpired()
    except jwt.PyJWTError:
        raise InvalidToken()
    
def create_refresh_token() -> str:
    return secrets.token_urlsafe(64)
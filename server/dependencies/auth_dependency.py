from fastapi import Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from beanie import PydanticObjectId
from bson.errors import InvalidId
from server.utils.exception_util import InvalidUserId, UserNotFound

from server.models import User
from server.utils.auth_util import decode_access_token


security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Security(security)) -> User:
    user_id = decode_access_token(credentials.credentials)
    try:
        user = await User.get(PydanticObjectId(user_id))
    except InvalidId:
        raise InvalidUserId()
    if not user:
        raise UserNotFound()
        
    return user
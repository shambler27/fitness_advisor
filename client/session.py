from typing import Optional

class Session:
    token: Optional[str] = None
    refresh_token: Optional[str] = None
    user_id: Optional[str] = None
    user_data: Optional[dict] = None 

    @classmethod
    def set_tokens(cls, access: str, refresh: str = None):
        cls.token = access
        if refresh:
            cls.refresh_token = refresh

    @classmethod
    def set_user(cls, data: dict):
        cls.user_data = data
        cls.user_id = data.get("id") or data.get("_id")

    @classmethod
    def clear(cls):
        cls.token = None
        cls.refresh_token = None
        cls.user_id = None
        cls.user_data = None

    @classmethod
    def is_logged_in(cls) -> bool:
        return cls.token is not None

    @classmethod
    def get_headers(cls) -> dict:
        if cls.token:
            return {"Authorization": f"Bearer {cls.token}"}
        return {}
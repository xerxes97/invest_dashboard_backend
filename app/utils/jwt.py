from datetime import timedelta, datetime
from jose import jwt
from app.core.config import settings
from app.models.user import User

def create_access_token(data: User, expires_delta: timedelta | None = None):
    to_encode = format_user_token_data(data)
    expire = datetime.now(tz=None) + (expires_delta or timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    ))
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

def decode_token(token: str) -> dict:
    return jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])

def format_user_token_data(user: User) -> dict:
    return {
        "id": user.id,
        "email": user.email,
        "is_active": user.is_active,
        "role": user.role,
    }
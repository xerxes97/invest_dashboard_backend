from datetime import timedelta, datetime, timezone
from jose import jwt
from app.core.config import settings
from app.dtos.auth import JWTToken
from app.models.user import User

def create_access_token(data: User):
    to_encode = format_user_token_data(data)
    expire = datetime.now(timezone.utc) + (timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    ))
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

def decode_token(token: str) -> JWTToken:
    return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.ALGORITHM])

def format_user_token_data(user: User) -> JWTToken:
    return {
        "id": user.id,
        "email": user.email,
        "is_active": user.is_active,
        "role": user.role,
    }
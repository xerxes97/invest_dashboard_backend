from fastapi import HTTPException
from app.config.db_session import SessionDep
from app.dtos.user import UserCreate
from app.dtos.auth import LoggedInUser, Login, JWTToken
from app.models.user import User
from app.services.user import get_user_by_email, create_user
from app.utils.security import _verify_password
from app.utils.jwt import create_access_token

def register_user(db: SessionDep, user: UserCreate) -> User:
    try:
        user_exists = get_user_by_email(db, user.email)
        if user_exists:
            raise HTTPException(status_code=400, detail="User already exists")
        return create_user(db, user)
    except Exception as e:
        print(e)
        raise

def login_user(db: SessionDep, user_login: Login) -> LoggedInUser:
    user = get_user_by_email(db, user_login.email)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    if (user.is_active is False):
        raise HTTPException(status_code=403, detail="Account is inactive")
    match_password = _verify_password(user_login.password, user.password)
    if not match_password:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token(user)
    return LoggedInUser(access_token=token, user=user)

def logout_user(_: SessionDep, user: JWTToken):
    print("User logged out", user)
    #TODO: Implement session logic here
        
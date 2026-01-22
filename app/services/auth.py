from fastapi import HTTPException
from app.config.db_session import SessionDep
from app.models.user import User, UserCreate
from app.models.auth import Login
from app.services.user import get_user_by_email, create_user
from passlib.context import CryptContext

def register_user(db: SessionDep, user: UserCreate) -> User:
    try:
        user_exists = get_user_by_email(db, user.email)
        if user_exists:
            raise HTTPException(status_code=400, detail="User already exists")
        return create_user(db, user)
    except Exception as e:
        print(e)
        raise

def login_user(db: SessionDep, user_login: Login) -> User:
    user = get_user_by_email(db, user_login.email)
    print(user[0])
    if user and _verify_password(user_login.password, user[0].password):
        return user[0]
    raise HTTPException(status_code=401, detail="Invalid email or password")

def _verify_password(password: str, hashed_password: str) -> bool:
    password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return password_context.verify(password, hashed_password)
        
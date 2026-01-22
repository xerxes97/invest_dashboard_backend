from fastapi import APIRouter
from app.models.user import UserCreate
from app.services.auth import register_user, login_user
from app.config.db_session import SessionDep
from app.models.user import UserRead
from app.models.auth import Login

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.post("/register", response_model=UserRead)
def register(db: SessionDep, user: UserCreate):
    return register_user(db, user)

@auth_router.post("/login", response_model=UserRead)
def login(db: SessionDep, user_login: Login):
    return login_user(db, user_login)
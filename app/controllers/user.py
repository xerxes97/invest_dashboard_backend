from fastapi import APIRouter
from app.services.user import get_all_users, check_alias_exists
from app.config.db_session import SessionDep

user_router = APIRouter(prefix="/users", tags=["users"])

@user_router.get("/")
async def get_users(db: SessionDep):
    return get_all_users(db)

@user_router.post("/check_alias")
async def check_alias(db: SessionDep, alias: str):
    return check_alias_exists(db, alias)
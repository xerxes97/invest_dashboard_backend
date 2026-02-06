from fastapi import APIRouter, Depends
from app.middleware.jwt_validator import get_current_user
from app.services.ghost_user import get_user_ghost_user_by_id, get_user_ghost_users, create_ghost_user, update_ghost_user, delete_ghost_user
from app.config.db_session import SessionDep
from app.dtos.ghost_user import GhostUserBase

ghost_user_router = APIRouter(prefix="/ghost_user", tags=["ghost_user"])

@ghost_user_router.get("/all")
async def get_ghost_users(db: SessionDep, current_user = Depends(get_current_user)) -> list[GhostUserBase]:
    return get_user_ghost_users(db, current_user)

@ghost_user_router.get("/{id}")
async def get_ghost_user_by_id(db: SessionDep, id: int, current_user = Depends(get_current_user)):
    return get_user_ghost_user_by_id(db, id, current_user)

@ghost_user_router.post("/")
async def create_ghost_user(db: SessionDep, user: GhostUserBase, current_user = Depends(get_current_user)):
    return create_ghost_user(db, user, current_user)

@ghost_user_router.put("/{id}")
async def update_ghost_user(db: SessionDep, id: int, user: GhostUserBase, current_user = Depends(get_current_user)):
    return update_ghost_user(db, id, user, current_user)

@ghost_user_router.delete("/{id}")
async def delete_ghost_user(db: SessionDep, id: int, current_user = Depends(get_current_user)):
    return delete_ghost_user(db, id, current_user)

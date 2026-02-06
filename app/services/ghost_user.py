from fastapi import HTTPException
from app.config.db_session import SessionDep
from app.dtos.auth import JWTToken
from app.dtos.ghost_user import GhostUserBase
from app.models.ghost_user import GhostUser
from sqlmodel import select

def get_user_ghost_user_by_id(db: SessionDep, id: int, user: JWTToken | None = None):
    statement = select(GhostUser).where(GhostUser.id == id)
    if user is not None:
        statement = statement.where(GhostUser.user_id == user.id)
    result = db.execute(statement).first()
    return result

def get_user_ghost_user_by_alias(db: SessionDep, name: str):
    statement = select(GhostUser).where(GhostUser.name == name)
    result = db.execute(statement).scalars().first()
    return result

def get_user_ghost_users(db: SessionDep, user: JWTToken):
    print("get_***", user)
    statement = select(GhostUser).where(GhostUser.user_id == user["id"])
    results = db.execute(statement).scalars().all()
    return results

def create_ghost_user(db: SessionDep, alias: str, user: JWTToken):
    try:
        ghost_user_exist = get_user_ghost_user_by_alias(db, alias)
        if ghost_user_exist is not None:
            raise HTTPException(status_code=400, detail="This temporal user already exists")
        ghost_user = GhostUser(name=alias, user_id=user.id)
        db.add(ghost_user)
        db.commit()
        db.refresh(ghost_user)
        return ghost_user
    except Exception as e:
        db.rollback()
        raise e

def update_ghost_user(db: SessionDep, id: str, ghost_user: GhostUserBase, user: JWTToken):
    try:
        ghost_user_exist = get_user_ghost_user_by_id(db, id, user)
        if ghost_user_exist is None:
            raise HTTPException(status_code=400, detail="This temporal user does not exist")
        ghost_user_exist.name = ghost_user.name
        db.commit()
        db.refresh(ghost_user_exist)
        return ghost_user_exist
    except Exception as e:
        db.rollback()
        raise e

def delete_ghost_user(db: SessionDep, id: int, user: JWTToken):
    try:
        ghost_user_exist = get_user_ghost_user_by_id(db, id, user)
        if ghost_user_exist is None:
            raise HTTPException(status_code=400, detail="This temporal user does not exist")
        db.delete(ghost_user_exist)
        db.commit()
        return ghost_user_exist
    except Exception as e:
        db.rollback()
        raise e

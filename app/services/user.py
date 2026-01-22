from app.config.db_session import SessionDep
from app.models import User
from sqlmodel import select
from app.config.db_session import SessionDep
from app.models.user import UserCreate
from passlib.context import CryptContext

def get_all_users(db: SessionDep) -> list[User]:
    statement = select(User)
    return db.execute(statement).all()

def get_user_by_email(db: SessionDep, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    return db.execute(statement).first()

def create_user(db: SessionDep, user: UserCreate) -> User:
    try:
        encrypted_password = _hash_password(user.password)
        user_data = user.model_dump(exclude={'password_confirm'})
        user_data['password'] = encrypted_password
        new_user = User(**user_data)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception as e:
        db.rollback()
        raise e
    
def check_alias_exists(db: SessionDep, alias: str) -> bool:
    statement = select(User).where(User.alias == alias)
    result = db.execute(statement).first()
    return result is not None
    
def _hash_password(password: str) -> str:
    password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return password_context.hash(password)
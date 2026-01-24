from passlib.context import CryptContext

def _hash_password(password: str) -> str:
    password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return password_context.hash(password)

def _verify_password(password: str, hashed_password: str) -> bool:
    password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return password_context.verify(password, hashed_password)
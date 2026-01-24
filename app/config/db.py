from sqlmodel import create_engine
from app.core.config import settings

user: str = settings.USER
password: str = settings.PASSWORD
server: str = settings.SERVER
port: str = settings.PORT
db: str = settings.DB

print(f"postgresql://{user}:{password}@{server}:{port}/{db}")

DATABASE_URL = f"postgresql://{user}:{password}@{server}:{port}/{db}"

engine = create_engine(DATABASE_URL, echo=True)
import os
from sqlmodel import create_engine
from dotenv import load_dotenv

load_dotenv()

user: str = os.getenv('USER') or 'default_user'
password: str = os.getenv('PASSWORD') or 'default_password'
server: str = os.getenv('SERVER') or 'localhost'
port: str = os.getenv('PORT') or '5432'
db: str = os.getenv('DB') or 'default_db'

print(f"postgresql://{user}:{password}@{server}:{port}/{db}")

DATABASE_URL = f"postgresql://{user}:{password}@{server}:{port}/{db}"

engine = create_engine(DATABASE_URL, echo=True)
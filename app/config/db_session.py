from typing import Annotated, Generator
from sqlalchemy.orm import Session
from app.config.db import engine
from fastapi import Depends

def get_db() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_db)]
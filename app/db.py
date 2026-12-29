from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine
from typing import Annotated
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "citas.db"
DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"
engine = create_engine(DATABASE_URL)

def create_table():
    from app import models

    SQLModel.metadata.create_all(engine)
    print("tablascreadas")
    
def get_session():
    with Session(engine) as session:
        yield session
SessionDep = Annotated[Session, Depends(get_session)]

if __name__ == "__main__":
    sys.path.insert(0, str(PROJECT_ROOT))
    create_table()


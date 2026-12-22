from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel, create_engine, select
from typing import Annotated

DATABASE_URL = "sqlite:///./citas.db"
engine = create_engine(DATABASE_URL)

def create_table():
    SQLModel.metadata.create_all(engine)
    print("tablascreadas")
def get_session():
    with Session(engine) as session:
        yield session
SessionDep = Annotated[Session, Depends(get_session)]


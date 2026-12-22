from fastapi import Depends, FastAPI, HTTPException
from app.db import create_table, SessionDep
from app.models import Service, ServiceCreate, ServicePublic

app = FastAPI(dependencies=[Depends(create_table, scope="lifespan")])

@app.get("/health")
async def salud():
    return{"Message": "Server ok"}

@app.post("/services", status_code=201, response_model=ServicePublic)
def create_service(services: ServiceCreate, session: SessionDep) -> ServiceCreate:
    db_service = Service.model_validate(services)
    session.add(db_service)
    session.commit()
    session.refresh(db_service)
    return db_service
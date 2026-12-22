from fastapi import Depends, FastAPI, HTTPException
from app.db import create_table, SessionDep
from app.models import (Service, ServiceCreate, ServicePublic,
                        Customer, CreateCustomer, CustomerPublic)
from sqlmodel import select, update
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app : FastAPI):
    create_table() 
    yield 

app = FastAPI(lifespan=lifespan)

@app.get("/health")
async def salud():
    return{"MS": "elpepeteseshpotaxioesotilin"}

#endpoints for services :33
@app.post("/services", status_code=201, response_model=ServicePublic)
def create_service(services: ServiceCreate, session: SessionDep) -> ServiceCreate:
    db_service = Service.model_validate(services)
    session.add(db_service)
    session.commit()
    session.refresh(db_service)
    return db_service

@app.get("/services", response_model=list[ServicePublic])
def read_service(session: SessionDep):
    services = session.exec(select(Service)).all()
    return services

@app.get("/services/{service_id}", response_model= ServicePublic)
def read_esp_service_data(service_id: int, session : SessionDep):
    service = session.get(Service, service_id)
    if not service:
        raise HTTPException(status_code=404, detail= "Service not found")
    return service

@app.put("/services/{service_id}", response_model=ServicePublic)
def replace_service(new_data : ServiceCreate, service_id: int, session: SessionDep) :
    service = session.get(Service, service_id)
    if not service:
        raise HTTPException(status_code=404, detail= "Service not found")
    service_data = new_data.model_dump()
    service.sqlmodel_update(service_data)
    session.add(service)
    session.commit()
    session.refresh(service)
    return service


@app.delete("/services/{service_id}")
def delete_service(service_id: int, session: SessionDep):
    service = session.get(Service, service_id) 
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    session.delete(service)
    session.commit()
    return {"ok": True}

#endpoints for customers :#######3333333333

@app.post("/customers", status_code=201, response_model= CustomerPublic)
def create_customer(customer: CreateCustomer, session : SessionDep ) -> CreateCustomer:
    db_customer = Customer.model_validate(customer)
    session.add(db_customer)
    session.commit()
    session.refresh(db_customer)
    return db_customer

@app.get("/customers", response_model=list[CustomerPublic])
def read_customer(session: SessionDep):
    customers = session.exec(select(Customer)).all()
    return customers

@app.get("/customers/{customer_id}", response_model= CustomerPublic)
def read_esp_customer_data(customer_id: int, session : SessionDep):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail= "Customer not found")
    return customer

@app.put("/customers/{customer_id}", response_model= CustomerPublic)
def change_cust_Data(new_data : CreateCustomer, customer_id: int, session :SessionDep):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer ID not found")
    customer_data = new_data.model_dump()
    customer.sqlmodel_update(customer_data)
    session.add(customer)
    session.commit()
    session.refresh(customer)
    return customer

@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int, session : SessionDep):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer ID not found")
    session.delete(customer)
    session.commit()
    return {"Done!": True}
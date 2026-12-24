from fastapi import APIRouter, HTTPException
from app.db import SessionDep
from app.models import CreateCustomer, CustomerPublic, Customer
from sqlmodel import select

customersrouter = APIRouter(prefix="/customers", tags=["customers"])

@customersrouter.post("/", status_code=201, response_model= CustomerPublic)
def create_customer(customer: CreateCustomer, session : SessionDep ) -> CreateCustomer:
    db_customer = Customer.model_validate(customer)
    session.add(db_customer)
    session.commit()
    session.refresh(db_customer)
    return db_customer

@customersrouter.get("/", response_model=list[CustomerPublic])
def read_customer(session: SessionDep):
    customers = session.exec(select(Customer)).all()
    return customers

@customersrouter.get("/{customer_id}", response_model= CustomerPublic)
def read_esp_customer_data(customer_id: int, session : SessionDep):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail= "Customer not found")
    return customer

@customersrouter.put("/{customer_id}", response_model= CustomerPublic)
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

@customersrouter.delete("/{customer_id}")
def delete_customer(customer_id: int, session : SessionDep):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer ID not found")
    session.delete(customer)
    session.commit()
    return {"Done!": True}
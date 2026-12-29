from fastapi import FastAPI
from app.db import create_table
from app.models import (Service, ServiceCreate, ServicePublic,
                        Customer, CreateCustomer, CustomerPublic)
from contextlib import asynccontextmanager
from .routers.servicesrouter import servicerouter 
from .routers.customersrouter import customersrouter
from app.routers.servicesrouter import servicerouter 
from app.routers.customersrouter import customersrouter

@asynccontextmanager
async def lifespan(app : FastAPI):
    create_table() 
    yield 

app = FastAPI(lifespan=lifespan)

app.include_router(servicerouter)
app.include_router(customersrouter)

@app.get("/health")
async def health_check():
    return {"message": "POTAXIOESOTILIN"}
    return {"message": "POTAXIOESOTILIN"}

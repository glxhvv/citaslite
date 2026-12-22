from sqlmodel import SQLModel, Field
from sqlalchemy import CheckConstraint

class ServiceBase(SQLModel):
    name : str = Field() 
    duration_min : int = Field(ge=10, le=240)
    active : int =Field(default=1) 

class Service(ServiceBase, table=True):
    __table_args__ = (
        CheckConstraint("duration_min BETWEEN 10 AND 240", name = "check_duration_range"),
    )
    id : int | None = Field(default= None,primary_key= True)
    name : str = Field() 
    duration_min : int = Field(ge=10, le=240)
    active : int =Field(default=1)

class ServiceCreate(ServiceBase):
    pass

class ServicePublic(ServiceCreate):
    id: int = Field(primary_key= True)

class Customer(SQLModel, table=True):
    id : int | None = Field(default= None, primary_key= True)
    name : str 
    phone: str 
    telegram_chat_id: str | None = None
    consent_reminders: int = Field(default=0)
    consent_at : str | None= None


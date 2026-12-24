from sqlmodel import SQLModel, Field 
from sqlalchemy import CheckConstraint
#services classes
class ServiceBase(SQLModel):
    name : str = Field(min_length=2, max_length=50)
    duration_min : int = Field(ge=10, le=240)
    active : int =Field(default=1) 

class Service(ServiceBase, table=True):
    __table_args__ = (
        CheckConstraint("duration_min BETWEEN 10 AND 240", name = "check_duration_range")
        , CheckConstraint("LENGTH(name) BETWEEN 2 AND 50", name= "check_name"))
    id : int | None = Field(default= None,primary_key= True)
    
class ServiceCreate(ServiceBase):
    pass

class ServicePublic(ServiceBase):
    id: int 

#customer classes
class CustomerBase(SQLModel):
    name : str = Field(min_length=2, max_length=80)
    phone: str = Field(min_length=10, max_length=12,
                       schema_extra={"pattern": r"^[\d+]{10,12}$"}) 


class Customer(CustomerBase, table=True):
    __table_args__ = (
        CheckConstraint("LENGTH(name) BETWEEN 2 AND 80", name="check_username")
        ,CheckConstraint("LENGTH(phone) BETWEEN 10 AND 12", name="phone_digits"))
    id : int | None = Field(default= None, primary_key= True)
    telegram_chat_id: str | None = None
    consent_reminders: int = Field(default=0)
    consent_at : str | None= None

    
class CreateCustomer(CustomerBase):
    pass

class CustomerPublic(CustomerBase):
    id: int
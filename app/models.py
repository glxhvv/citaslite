import datetime as dt
from datetime import timezone, time
from sqlmodel import SQLModel, Field 
from sqlalchemy import CheckConstraint, Enum
import secrets
from enum import Enum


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



#Bussiness classes
class BusinessHoursBase(SQLModel):
    weekday: int = Field(ge=0, le=6)
    open_time: time 
    close_time: time 

class BusinessHours(BusinessHoursBase, table=True):
    __table_args__ = (
        CheckConstraint("weekday BETWEEN 0 AND 6", name = "check_weekday_range")
        , CheckConstraint("open_time BETWEEN '00:00' AND '23:59'", name= "check_open_time")
        , CheckConstraint("close_time BETWEEN '00:00' AND '23:59'", name= "check_close_time")
    )
    id : int | None = Field(default= None,primary_key= True)

class BusinessHoursCreate(BusinessHoursBase):
    pass

class BusinessHoursPublic(BusinessHoursBase):
    id: int

#Appointment classes
class AppointmentStatus(str, Enum):
    scheduled = "scheduled"
    completed = "completed"
    canceled = "canceled"

class AppointmentBase(SQLModel):
    customer_id: int = Field(foreign_key="customer.id")
    service_id: int = Field(foreign_key="service.id")
    starts_at_utc: int = Field(
        ge=1_767_225_600,
        le=4_102_444_800,
    )

class Appointment(AppointmentBase, table=True):
    __table_args__ = (
        CheckConstraint(
            "status IN ('scheduled', 'completed', 'canceled')",
            name="check_status",
        ),
        CheckConstraint(
            "ends_at_utc > starts_at_utc",
            name="check_ends_after_starts"
        )
    )
    id : int | None = Field(default= None,primary_key= True)
    public_token : str = Field(default_factory=secrets.token_urlsafe, unique=True)
    ends_at_utc : int
    status : AppointmentStatus = Field(default=AppointmentStatus.scheduled)
    created_at : int = Field(default_factory=lambda: int(dt.datetime.now(timezone.utc).timestamp()))

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentPublic(AppointmentBase):
    id: int
    public_token: str
    ends_at_utc: int 
    status: AppointmentStatus
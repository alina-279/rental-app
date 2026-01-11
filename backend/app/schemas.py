from pydantic import BaseModel, EmailStr, constr
from typing import Optional
from datetime import date

# ----------------- USER -----------------
class UserCreate(BaseModel):
    name: constr(min_length=1) # type: ignore
    email: EmailStr
    password: constr(min_length=6) # type: ignore
    role: constr(min_length=1) # type: ignore

class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: str

    model_config = {
        "from_attributes": True
        }


class UserLogin(BaseModel):
    email: EmailStr
    password: str

# ----------------- PROPERTY -----------------
class PropertyCreate(BaseModel):
    title: str
    location: str
    rent_per_day: float
    owner_id: int

class PropertyOut(BaseModel):
    id: int
    title: str
    location: str
    rent_per_day: float

    model_config = {
        "from_attributes": True
        }

# ----------------- BOOKING -----------------
class BookingCreate(BaseModel):
    property_id: int
    user_id: int
    start_date: date
    end_date: date

class BookingOut(BaseModel):
    booking_id: int
    property_id: int
    user_id: int
    start_date: date
    end_date: date
    total_amount: float
    status: str

    model_config = {
        "from_attributes": True
        }


# ----------------- PAYMENT -----------------
class PaymentCreate(BaseModel):
    booking_id: int
    amount: float
    payment_method: str

class PaymentOut(BaseModel):
    payment_id: int
    status: str

    model_config = {
        "from_attributes": True
        }

from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, Depends
from fastapi import Header
from sqlalchemy.orm import Session
from app.database import engine, Base, get_db
from app.models.user import User
from app.models.property import Property
from app.models.booking import Booking
from app.models.payment import Payment
from app.schemas import *
from app.crud import *

app = FastAPI(title="Rental Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Backend is running"}

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

# ----------------- USER -----------------
@app.post("/users/register", response_model=UserOut, status_code=201)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    if get_user_by_email(db, user.email):
        raise HTTPException(status_code=409, detail="Email already exists")
    return create_user(db, user)

@app.post("/users/login")
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, user.email)

    # 1️⃣ Check if user exists
    if db_user is None:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # 2️⃣ Compare passwords (force string for Pylance)
    if str(db_user.password) != user.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # 3️⃣ Return token, userId, and role
    token = f"fake-token-for-{db_user.id}"
    return {
        "token": token,
        "userId": db_user.id,
        "role": db_user.role
    }

# ----------------- PROPERTY -----------------
# @app.post("/properties/", response_model=PropertyOut, status_code=201)
# def add_property(prop: PropertyCreate, db: Session = Depends(get_db)):
#     return create_property(db, prop)

# from fastapi import Header

@app.post("/properties/", response_model=PropertyOut, status_code=201)
def add_property(prop: PropertyCreate, db: Session = Depends(get_db), x_role: str = Header(None)):
    # ✅ Check role header
    if x_role != "owner":
        raise HTTPException(status_code=403, detail="Only owners can add properties")
    return create_property(db, prop)


@app.get("/properties/", response_model=list[PropertyOut])
def list_properties(db: Session = Depends(get_db)):
    return get_all_properties(db)

# @app.put("/properties/{property_id}")
# def update_property_endpoint(property_id: int, prop: PropertyCreate, db: Session = Depends(get_db)):
#     updated = update_property(db, property_id, prop.dict())
#     if not updated:
#         raise HTTPException(status_code=404, detail="Property not found")
#     return {"message": "Property updated successfully"}

from fastapi import Header

@app.put("/properties/{property_id}",response_model=PropertyOut)
def update_property_endpoint(
    property_id: int,
    prop: PropertyCreate,
    db: Session = Depends(get_db),
    x_user_id: int = Header(...)
):
    property_obj = (
        db.query(Property)
        .filter(Property.id == property_id)
        .first()
    )

    if property_obj is None:
        raise HTTPException(status_code=404, detail="Property not found")

    owner_id: int = property_obj.owner_id

    if owner_id != x_user_id:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to update this property"
        )

    property_obj.title = prop.title
    property_obj.location = prop.location
    property_obj.rent_per_day = prop.rent_per_day

    db.commit()
    db.refresh(property_obj)

    return property_obj


    return {"message": "Property updated successfully"}


@app.delete("/properties/{property_id}")
def delete_property_endpoint(
    property_id: int,
    user_id: int,  # owner id from frontend
    db: Session = Depends(get_db)
):
    property_obj = db.query(Property).filter(Property.id == property_id).first()

    if not property_obj:
        raise HTTPException(status_code=404, detail="Property not found")

    #  Owner check
    if property_obj.owner_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")

    db.delete(property_obj)
    db.commit()

    return {"message": "Property deleted successfully"}


# ----------------- BOOKING -----------------
# @app.post("/bookings/", response_model=BookingOut, status_code=201)
# def create_booking_endpoint(booking: BookingCreate, db: Session = Depends(get_db)):
#     prop = db.query(Property).filter(Property.id == booking.property_id).first()
#     if not prop:
#         raise HTTPException(status_code=404, detail="Property not found")
#     # 2️⃣ Validate date range
#     if booking.end_date < booking.start_date:
#         raise HTTPException(
#             status_code=400,
#             detail="End date cannot be before start date"
#         )
#     # 3️⃣ Check availability
#     if not is_property_available(
#         db,
#         booking.property_id,
#         booking.start_date,
#         booking.end_date
#     ):
#         raise HTTPException(
#             status_code=409,
#             detail="Property is not available for selected dates"
#         )
#     return create_booking(db, booking, prop.rent_per_day) # type: ignore




@app.post("/bookings/", response_model=BookingOut, status_code=201)
def create_booking_endpoint(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    x_user_id: int = Header(...),
    x_role: str = Header(...)
):
    # 1️⃣ Only renters can book
    if x_role != "renter":
        raise HTTPException(
            status_code=403,
            detail="Only renters can create bookings"
        )

    prop = db.query(Property).filter(Property.id == booking.property_id).first()
    if not prop:
        raise HTTPException(status_code=404, detail="Property not found")

    # 2️⃣ Owner cannot book own property
    if prop.owner_id == x_user_id:
        raise HTTPException(
            status_code=403,
            detail="Owner cannot book their own property"
        )

    # 3️⃣ Validate date range
    if booking.end_date < booking.start_date:
        raise HTTPException(
            status_code=400,
            detail="End date cannot be before start date"
        )

    # 4️⃣ Check availability
    if not is_property_available(
        db,
        booking.property_id,
        booking.start_date,
        booking.end_date
    ):
        raise HTTPException(
            status_code=409,
            detail="Property is not available"
        )

    booking.user_id = x_user_id  # 🔥 override frontend input

    return create_booking(db, booking, prop.rent_per_day)

@app.get("/bookings/user/{user_id}", response_model=list[BookingOut])
def user_bookings(user_id: int, db: Session = Depends(get_db)):
    return get_user_bookings(db, user_id)

@app.post("/payments/", response_model=PaymentOut, status_code=200)
def process_payment(payment: PaymentCreate, db: Session = Depends(get_db)):

    result = create_payment(db, payment)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return result

# @app.patch("/bookings/{booking_id}/cancel")
# def cancel_booking(booking_id: int, db: Session = Depends(get_db)):
#     booking = db.query(Booking).filter(Booking.booking_id == booking_id).first()
#     if not booking:
#         raise HTTPException(status_code=404, detail="Booking not found")
#     booking.status = "cancelled" # type: ignore
#     db.commit()
#     db.refresh(booking)
#     return {"message": "Booking cancelled", "status": booking.status}

@app.patch("/bookings/{booking_id}/cancel")
def cancel_booking(booking_id: int, db: Session = Depends(get_db), x_user_id: int = Header(...)):
    booking = db.query(Booking).filter(Booking.booking_id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    if booking.user_id != x_user_id:
        raise HTTPException(status_code=403, detail="Not allowed to cancel this booking")
    booking.status = "cancelled"
    db.commit()
    db.refresh(booking)
    return {"message": "Booking cancelled", "status": booking.status}



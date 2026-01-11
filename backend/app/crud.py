from sqlalchemy.orm import Session
from app.models.user import User
from app.models.property import Property
from app.models.booking import Booking
from app.models.payment import Payment
from app.schemas import UserCreate, PropertyCreate, BookingCreate, PaymentCreate
from datetime import datetime

# ----------------- USER -----------------
def create_user(db: Session, user: UserCreate):
    db_user = User(name=user.name, email=user.email, password=user.password, role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

# ----------------- PROPERTY -----------------
def create_property(db: Session, prop: PropertyCreate):
    db_prop = Property(**prop.dict())
    db.add(db_prop)
    db.commit()
    db.refresh(db_prop)
    return db_prop

def get_all_properties(db: Session):
    return db.query(Property).all()

def update_property(db: Session, property_id: int, data: dict):
    prop = db.query(Property).filter(Property.id == property_id).first()
    if not prop:
        return None
    for key, value in data.items():
        setattr(prop, key, value)
    db.commit()
    db.refresh(prop)
    return prop

# ----------------- BOOKING -----------------
def create_booking(db: Session, booking: BookingCreate, rent_per_day: float):

    # # 1️⃣ Check availability
    # if not is_property_available(
    #     db,
    #     booking.property_id,
    #     booking.start_date,
    #     booking.end_date
    # ):
    #     return None

    # 2️⃣ Calculate total days
    total_days = (booking.end_date - booking.start_date).days + 1
    total_amount = total_days * rent_per_day

    # 3️⃣ Create booking
    db_booking = Booking(
        property_id=booking.property_id,
        user_id=booking.user_id,
        start_date=booking.start_date,
        end_date=booking.end_date,
        total_amount=total_amount,
        status="confirmed"
    )

    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)

    return db_booking


def get_user_bookings(db: Session, user_id: int):
    return db.query(Booking).filter(Booking.user_id == user_id).all()

# ----------------- PAYMENT -----------------
def create_payment(db: Session, payment: PaymentCreate):

    booking = db.query(Booking).filter(
        Booking.booking_id == payment.booking_id
    ).first()

    if not booking:
        return None

    booking.status = "confirmed"

    db_payment = Payment(
        booking_id=payment.booking_id,
        amount=payment.amount,
        payment_method=payment.payment_method,
        status="paid"
    )

    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)

    return db_payment


def is_property_available(
    db: Session,
    property_id: int,
    start_date,
    end_date
):
    overlapping_booking = db.query(Booking).filter(
        Booking.property_id == property_id,
        Booking.start_date <= end_date,
        Booking.end_date >= start_date
    ).first()

    return overlapping_booking is None


# from sqlalchemy import Column, Integer, ForeignKey, Date, TIMESTAMP, String, Float
# from app.database import Base
# from datetime import datetime

# class Booking(Base):
#     __tablename__ = "bookings"

#     booking_id = Column(Integer, primary_key=True, index=True)
#     property_id = Column(Integer, ForeignKey("properties.id"), nullable=False)
#     user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

#     start_date = Column(Date, nullable=False)
#     end_date = Column(Date, nullable=False)

#     total_amount = Column(Float, nullable=False)
#     status = Column(String(20), default="confirmed")
#     created_at = Column(TIMESTAMP, default=datetime.utcnow)

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey, Date, String, Float, TIMESTAMP
from app.database import Base
from datetime import datetime


class Booking(Base):
    __tablename__ = "bookings"

    booking_id: Mapped[int] = mapped_column(primary_key=True, index=True)
    property_id: Mapped[int] = mapped_column(ForeignKey("properties.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    start_date: Mapped[datetime] = mapped_column(Date, nullable=False)
    end_date: Mapped[datetime] = mapped_column(Date, nullable=False)

    total_amount: Mapped[float] = mapped_column(Float, nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="confirmed")
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, default=datetime.utcnow
    )

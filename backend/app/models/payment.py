# from sqlalchemy import Column, Integer, ForeignKey, Float, String, TIMESTAMP
# from app.database import Base
# from datetime import datetime

# class Payment(Base):
#     __tablename__ = "payments"

#     payment_id = Column(Integer, primary_key=True, index=True)
#     booking_id = Column(Integer, ForeignKey("bookings.booking_id"), nullable=False)
#     amount = Column(Float, nullable=False)
#     payment_method = Column(String(50), nullable=False)
#     status = Column(String(20), default="paid")
#     created_at = Column(TIMESTAMP, default=datetime.utcnow)

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey, Float, String, TIMESTAMP
from app.database import Base
from datetime import datetime


class Payment(Base):
    __tablename__ = "payments"

    payment_id: Mapped[int] = mapped_column(primary_key=True, index=True)
    booking_id: Mapped[int] = mapped_column(ForeignKey("bookings.booking_id"))
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    payment_method: Mapped[str] = mapped_column(String(50), nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="paid")
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, default=datetime.utcnow
    )

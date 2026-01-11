# from sqlalchemy import Column, Integer, String, Float, ForeignKey, TIMESTAMP
# from app.database import Base
# from datetime import datetime

# class Property(Base):
#     __tablename__ = "properties"

#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String(200), nullable=False)
#     location = Column(String(200), nullable=False)
#     rent_per_day = Column(Float, nullable=False)
#     owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
#     created_at = Column(TIMESTAMP, default=datetime.utcnow)

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Float, ForeignKey, TIMESTAMP
from app.database import Base
from datetime import datetime


class Property(Base):
    __tablename__ = "properties"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    location: Mapped[str] = mapped_column(String(200), nullable=False)
    rent_per_day: Mapped[float] = mapped_column(Float, nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, default=datetime.utcnow
    )

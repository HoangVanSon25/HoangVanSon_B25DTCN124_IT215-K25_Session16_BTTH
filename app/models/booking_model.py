from sqlalchemy import Column, Integer, ForeignKey
from database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    driver_id = Column(Integer, ForeignKey(
        "drivers.id", ondelete="CASCADE"), nullable=False)
    car_id = Column(Integer, ForeignKey(
        "cars.id", ondelete="CASCADE"), nullable=False)

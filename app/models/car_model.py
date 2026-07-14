from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, autoincrement=True)
    license_plate = Column(String(20), nullable=False)
    status = Column(String(20), default="AVAILABLE")

    drivers = relationship(
        "Driver", secondary="bookings", back_populates="cars")

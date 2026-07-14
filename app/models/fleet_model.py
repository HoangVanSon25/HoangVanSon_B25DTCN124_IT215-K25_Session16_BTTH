from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Fleet(Base):
    __tablename__ = "fleets"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)

    drivers = relationship("Driver", back_populates="fleet")

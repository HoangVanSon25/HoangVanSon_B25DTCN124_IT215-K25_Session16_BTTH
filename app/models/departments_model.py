from sqlalchemy.orm import relationship

from database import Base
from sqlalchemy import Column, Integer, String


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    students = relationship("Student", back_populates="department")

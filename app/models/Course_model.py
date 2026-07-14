from sqlalchemy.orm import relationship
from database import Base
from sqlalchemy import Column, Integer, String


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    status = Column(String(255), nullable=True)

    enrollments = relationship("Enrollment", back_populates="course")

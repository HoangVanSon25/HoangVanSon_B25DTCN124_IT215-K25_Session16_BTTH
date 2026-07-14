from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255), nullable=False)
    status = Column(String(50), nullable=False)
    department_id = Column(Integer, ForeignKey(
        "departments.id"), nullable=False)

    enrollments = relationship("Enrollment", back_populates="students")
    department = relationship("Department", back_populates="students")

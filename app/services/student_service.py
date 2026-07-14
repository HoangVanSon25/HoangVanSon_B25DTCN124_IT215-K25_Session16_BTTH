from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Student
from models import Department
from models import Course
from models import Enrollment


def get_student(db: Session, student_id: int):
    student_found = db.query(Student).filter(Student.id == student_id).first()
    if not student_found:
        raise HTTPException(status_code=404, detail="Student not found")
    department_found = db.query(Department).filter(
        Department.id == student_found.department_id).first()
    enumerated_courses = db.query(Course).join(Enrollment).filter(
        Enrollment.student_id == student_id).all()

    course_ids = [course.id for course in enumerated_courses]
    courses = db.query(Course).filter(Course.id.in_(course_ids)).all()

    return {
        "id": student_found.id,
        "full_name": student_found.full_name,
        "status": student_found.status,
        "department": {
            "id": department_found.id,
            "name": department_found.name
        },
        "courses": [
            {
                "id": course.id,
                "name": course.name,
                "status": course.status
            } for course in courses
        ]
    }

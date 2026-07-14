from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.enrollments_model import Enrollment
from models.student_model import Student
from models.Course_model import Course


def create_enrollment(db: Session, student_id: int, course_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")

    if student.status != "ACTIVE":
        raise HTTPException(status_code=400, detail="Sinh viên không ở trạng thái ACTIVE")

    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")

    if course.status != "OPEN":
        raise HTTPException(status_code=400, detail="Khóa học không ở trạng thái OPEN")

    existing_enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == student_id,
        Enrollment.course_id == course_id
    ).first()
    if existing_enrollment:
        raise HTTPException(
            status_code=400, detail="Sinh viên đã đăng ký khóa học này")

    new_enrollment = Enrollment(student_id=student_id, course_id=course_id)
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment

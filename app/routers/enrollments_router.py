from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.enrollments_schema import EnrollmentCreate
from services.enrollments_service import create_enrollment

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("")
def enroll_student(enrollment_data: EnrollmentCreate, db: Session = Depends(get_db)):
    return create_enrollment(
        db=db, 
        student_id=enrollment_data.student_id, 
        course_id=enrollment_data.course_id
    )

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.student_service import get_student
from database import get_db

router = APIRouter()


@router.get("/students/{student_id}")
def get_student_endpoint(student_id: int, db: Session = Depends(get_db)):
    return get_student(db, student_id)

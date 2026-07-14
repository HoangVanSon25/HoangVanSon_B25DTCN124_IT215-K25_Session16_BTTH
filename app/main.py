from fastapi import FastAPI
from database import engine, Base
from routers.student_router import router as student_router
from routers.enrollments_router import router as enrollments_router
import models
Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(student_router)
app.include_router(enrollments_router)

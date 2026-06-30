from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]

registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int

@app.post("/registrations", status_code=201)
def create_registration(reg: RegistrationCreate):
    
    student_exists = any(s["id"] == reg.student_id for s in students)
    if not student_exists:
        raise HTTPException(
            status_code=404, 
            detail="Student not found"
        )
        
    target_course = next((c for c in courses if c["id"] == reg.course_id), None)
    if not target_course:
        raise HTTPException(
            status_code=404, 
            detail="Course not found"
        )

    for r in registrations:
        if r["student_id"] == reg.student_id and r["course_id"] == reg.course_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Student already registered this course"
            )

    current_enrolled = sum(1 for r in registrations if r["course_id"] == reg.course_id)
    if current_enrolled >= target_course["capacity"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Course is full"
        )

    new_registration = {
        "id": len(registrations) + 1,
        "student_id": reg.student_id,
        "course_id": reg.course_id
    }
    registrations.append(new_registration)
    
    return {
        "message": "Registration created successfully",
        "data": new_registration
    }
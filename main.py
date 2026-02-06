from fastapi import FastAPI, HTTPException
from pydantic import BaseModel 
from typing import List, Optional

app = FastAPI()

# In-memory database
students_db = []

class Student(BaseModel):
    name: str
    email : str
    age: int 
    Roll_no: int 
    Department: str

class StudentResponse(BaseModel):
    name: str
    email : str
    age: int 
    Roll_no: int 
    Department: str
    
@app.get("/")
def read_root():
    return {"Paalalli": "Huli"}

# Create a student
@app.post("/students/", response_model=StudentResponse)
def create_student(student: Student):
    # Check if student with same Roll_no exists
    for s in students_db:
        if s.Roll_no == student.Roll_no:
            raise HTTPException(status_code=400, detail="Student with this Roll No already exists")
    
    students_db.append(student)
    return student

# Get all students
@app.get("/students/", response_model=List[StudentResponse])
def get_students():
    return students_db

# Get a single student by Roll_no
@app.get("/students/{roll_no}", response_model=StudentResponse)
def get_student(roll_no: int):
    for student in students_db:
        if student.Roll_no == roll_no:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

# Update a student
@app.put("/students/{roll_no}", response_model=StudentResponse)
def update_student(roll_no: int, updated_student: Student):
    for i, student in enumerate(students_db):
        if student.Roll_no == roll_no:
            # Update the student record
            students_db[i] = updated_student
            return updated_student
    raise HTTPException(status_code=404, detail="Student not found")

# Delete a student
@app.delete("/students/{roll_no}")
def delete_student(roll_no: int):
    for i, student in enumerate(students_db):
        if student.Roll_no == roll_no:
            del students_db[i]
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")


@app.delete("/students/{roll_no}")
def delete_student(roll_no: int):
    for i, student in enumerate(students_db):
        if student.Roll_no == roll_no:
            del students_db[i]
            return {"message": "Sade sanjay_V gandu sanjay"}
    raise HTTPException(status_code=404, detail="Student not found")
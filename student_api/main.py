from fastapi import FastAPI

from pydantic import BaseModel, Field, EmailStr

class Student(BaseModel): #pydantic model
    name: str = Field(min_length=3)
    age: int = Field(ge=16, le=30)
    email: EmailStr
    cgpa: float = Field(ge=0, le=10)

class Course(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    duration: int = Field(gt=0)
    price: float = Field(ge=0)
    is_active: bool = True

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Welcome to Student API"}


@app.get("/courses/{course_id}")
async def get_course(course_id: int):
    return {
        "course_id": course_id,
        "course_name": "Python Backend Development",
        "duration": 6
    }

@app.get("/products")
async def get_product(category: str, limit: int = 10):
    return{
        "category":category,
        "limit": limit
    }

@app.get("/students")
async def get_student(department: str, year: int = 1, limit: int = 10):
    return{
        "department": department,
        "year": year,
        "limit": limit
    }


# @app.post("/students")
# async def create_student(student: Student):
#     return {
#         "message": "Student created successfully",
#         "student": student
#     }

@app.post("/courses")
async def create_course(course: Course):
    return{
        "message": "Course created successfully",
        "course": course,
    }

@app.post("/students")
async def create_student(student: Student):
    return{
        "message": "Student created successfully",
        "student": student
    }

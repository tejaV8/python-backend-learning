from fastapi import FastAPI, HTTPException, Response, status

from pydantic import BaseModel, Field, EmailStr

students_db = {}


class Student(BaseModel):
    name: str = Field(min_length=3)
    age: int = Field(ge=16, le=30)
    email: EmailStr
    cgpa: float = Field(ge=0, le=10)

    department: str
    year: int = 1
    phone: str | None = None


class StudentResponse(BaseModel):
    name: str
    department: str
    cgpa: float


class StudentListResponse(BaseModel):
    id: int
    name: str
    department: str
    cgpa: float

class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3)
    age: int | None = Field(default=None, ge=16, le=30)
    email: EmailStr | None = None
    cgpa: float | None = Field(default=None, ge=0, le=10)
    department: str | None = None
    year: int | None = None
    phone: str | None = None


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
        "duration": 6,
    }


@app.get("/products")
async def get_product(category: str, limit: int = 10):
    return {"category": category, "limit": limit}


# @app.get("/students")
# async def get_student(department: str, year: int = 1, limit: int = 10):
#     return{
#         "department": department,
#         "year": year,
#         "limit": limit
#     }


# @app.post("/students")
# async def create_student(student: Student):
#     return {
#         "message": "Student created successfully",
#         "student": student
#     }


@app.post("/courses")
async def create_course(course: Course):
    return {
        "message": "Course created successfully",
        "course": course,
    }


@app.post("/students", response_model=StudentListResponse, status_code=201)
async def create_student(student: Student):

    student_id = len(students_db) + 1

    student_data = student.model_dump()

    students_db[student_id] = student_data

    return {"id": student_id, **student_data}


# CRUD - READ ALL
@app.get("/students", response_model=list[StudentListResponse])
async def read_all_record():
    return [
        {"id": student_id, **student_data}
        for student_id, student_data in students_db.items()
    ]


# CRUD - READ ONE
@app.get("/students/{student_id}", response_model=StudentResponse)
async def read_one_record(student_id: int):

    if student_id in students_db:
        return students_db[student_id]
    raise HTTPException(status_code=404, detail="Student not found")


# CRUD - UPDATE A STUDENT
@app.put("/students/{student_id}")
async def update_a_student(student_id: int, student: Student):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")

    student_data = student.model_dump()

    students_db[student_id] = student_data

    return {"id": student_id, **student_data}


@app.delete(
    "/students/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_student(student_id: int):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")

    students_db.pop(student_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.patch("/students/{student_id}", response_model=StudentUpdate)
async def update_student(student_id: int, student_update: StudentUpdate):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")

    updated_data = student_update.model_dump(exclude_unset = True)

    students_db[student_id].update(updated_data)
    return{
        "id": student_id,
        **students_db[student_id]
    }

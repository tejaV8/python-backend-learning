
from fastapi import APIRouter, HTTPException, Response, status

from app.services.student import (
    create_student_record,
    get_all_students,
    get_student_by_id,
    update_student_record,
    patch_student_record,
    delete_student_record
)

from app.schemas.student import (
    Student,
    StudentUpdate,
    StudentResponse,
    StudentListResponse,
)

router = APIRouter()


@router.post(
    "/students",
    response_model=StudentListResponse,
    status_code=201
)
async def create_student(student: Student):

    student_data = student.model_dump()

    student_id, saved_student = create_student_record(student_data)

    return {
        "id": student_id,
        **saved_student
    }


# CRUD - GET ALL
@router.get("/students", response_model=list[StudentListResponse])
async def read_all_record():
    return get_all_students()


# CRUD - GET ONE
@router.get("/students/{student_id}", response_model=StudentResponse)
async def read_one_record(student_id: int):

    student = get_student_by_id(student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# CRUD - UPDATE A STUDENT
@router.put("/students/{student_id}", response_model=StudentListResponse)
async def update_a_student(student_id: int, student: Student):
    student_data = student.model_dump()

    updated_record = update_student_record(student_id, student_data)

    if updated_record is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return updated_record


@router.delete("/students/{student_id}", status_code=status.HTTP_200_OK)
async def delete_student(student_id: int):
    result = delete_student_record(student_id)

    if result is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}



@router.patch(
    "/students/{student_id}",
    response_model=StudentListResponse
)
async def update_student(student_id: int, student_update: StudentUpdate):

    updated_data = student_update.model_dump(exclude_unset=True)

    updated_record = patch_student_record(student_id, updated_data)

    if updated_record is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return updated_record

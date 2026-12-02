from pydantic import BaseModel, Field, EmailStr


class Student(BaseModel):
    name: str = Field(min_length=3)
    age: int = Field(ge=16, le=30)
    email: EmailStr
    cgpa: float = Field(ge=0, le=10)
    department: str
    year: int = 1
    phone: str | None = None


class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3)
    age: int | None = Field(default=None, ge=16, le=30)
    email: EmailStr | None = None
    cgpa: float | None = Field(default=None, ge=0, le=10)
    department: str | None = None
    year: int | None = None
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

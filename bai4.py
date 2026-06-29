# Phân tích

# Input:
# Nhận dữ liệu học viên từ request body (JSON)

# Output:
# - Thành công: thêm học viên và trả về thông báo
# - Thất bại: trả về lỗi nếu dữ liệu không hợp lệ

# Giải pháp 1:
# Dùng if để kiểm tra từng trường dữ liệu.

# Giải pháp 2:
# Dùng Pydantic để validate dữ liệu, sau đó kiểm tra email trùng.

# So sánh:
# - Giải pháp 1: dễ hiểu nhưng viết nhiều code.
# - Giải pháp 2: code ngắn gọn, dễ quản lý hơn.

# Lựa chọn:
# Chọn giải pháp 2 vì FastAPI hỗ trợ sẵn Pydantic,
# giúp validate nhanh và ít phải viết code.

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

# Dữ liệu mẫu
students = [
    {
        "full_name": "Nguyen Van B",
        "email": "existing@gmail.com",
        "age": 20,
        "course": "python",
        "phone": "0988888888"
    }
]

# Model
class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str

# API thêm học viên
@app.post("/students")
def add_student(student: Student):

    # Kiểm tra email trùng
    for s in students:
        if s["email"] == student.email:
            raise HTTPException(
                status_code=400,
                detail="Email đã tồn tại trong hệ thống"
            )

    students.append(student.model_dump())

    return {
        "message": "Thêm học viên thành công",
        "student": student
    }
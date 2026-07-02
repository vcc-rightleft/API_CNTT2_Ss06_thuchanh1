from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class Course(BaseModel):
    id: int = Field(..., examples=[4])
    code: str = Field(..., examples=['JS101'])
    name: str = Field(..., min_length=1, examples=['JavaScript Basic'])
    duration: int = Field(..., ge=1, examples=[20])
    fee: int = Field(..., ge=0, examples=[2000000])

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.get('/courses')
def get_courses(
    keyword: Optional[str] = None,
    min_fee: Optional[int] = None,
    max_fee: Optional[int] = None
):
    lst = courses

    if keyword:
        k = keyword.lower().strip()
        lst = [c for c in lst if k in c["name"].lower() or k in c["code"].lower()]

    if min_fee is not None:
        lst = [c for c in lst if c["fee"] >= min_fee]

    if max_fee is not None:
        lst = [c for c in lst if c["fee"] <= max_fee]

    return lst

@app.post("/courses")
def add_course(course: Course):
    for c in courses:
        if c["code"].strip().upper() == course.code.strip().upper():
            raise HTTPException(status_code=400, detail="Mã khóa học đã tồn tại")

    new_course = {
        "id": course.id,
        "code": course.code.strip(),
        "name": course.name.strip(),
        "duration": course.duration,
        "fee": course.fee
    }
    courses.append(new_course)
    return {"message": "Course added successfully", "data": new_course}

@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return c
    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")

@app.put("/courses/{course_id}")
def update_course(course_id: int, updated_data: Course):
    for c in courses:
        if c["id"] == course_id:
            c["code"] = updated_data.code.strip()
            c["name"] = updated_data.name.strip()
            c["duration"] = updated_data.duration
            c["fee"] = updated_data.fee
            return {"message": "Cập nhật thành công", "data": c}
    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học để cập nhật")

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            courses.remove(c)
            return {"message": "Xóa khóa học thành công"}
    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học để xóa")
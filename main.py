import json
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

JSON_FILE = "courses.json"


class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str


def read_file():
    if not os.path.exists(JSON_FILE):
        return []
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def write_file(data):
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)



@app.get("/courses")
def get_courses():
    return read_file()



@app.post("/courses")
def add_course(course: Course):
    try:
        
        data = read_file()
        
        new_data = course.model_dump()
        data.append(new_data)
        
        write_file(data)
        return {"message": "성공적으로 추가되었습니다!", "added": new_data}
    except Exception:
        
        raise HTTPException(status_code=400, detail="데이터 형식이 잘못되었습니다.")
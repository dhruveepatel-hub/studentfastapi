from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

stu = []


class students(BaseModel):
    name:str
    enrollment:int
    course:str

@app.post("/poststudents/")
def create_student(student:students):
    stu.append(student.dict())
    return{
        "msg":"student added successfully",
        "data":stu
    }
@app.get("/getstudents/")
def get_student():
    return{
        "msg":"student recieved successfully",
        "data":stu
    }

@app.get("/getstudentsById/{enrollment}")
def get_student_by_id(enrollment:int):
    for student in stu:
        if student["enrollment"]==enrollment:
            return{
                "msg":"student data recieved successfully",
                "data":student
            }
    return{
        "msg":"student not found"
    }

@app.put("/putstudents/{enrollment}")
def update(enrollment:int , up_stu:students):
    for student in stu:
        if student["enrollment"] == enrollment:
            student["enrollment"] = up_stu.enrollment
            student["name"] = up_stu.name
            student["course"] = up_stu.course
            return{
                "msg":"student data updated successfully",
                "data": student
            }
    return{
        "msg":"student not found"
    }

@app.delete("/deletestudentbyid/{id}")
def delete_student_by_id(enrollment:int):
    for student in stu:
        if student["enrollment"]==enrollment:
            stu.remove(student)
            return{
                "msg":"student deleted successfully",
                "data": student
            }
    return{
        "msg":"student not found",
        
    }


@app.delete("/deletestudents/")
def delete_student():
    stu.clear()
    return{
        "msg":"data deleted successfully",
        "data":stu
    }

@app.delete("/softdeletestudent/{enrollment}")
def soft_delete_student(enrollment:int):
    for student in stu:
        if student["enrollment"] == enrollment:
            student["is_deleted"] = True
            return{
                "msg":"student data soft deleted successfully",
                "data":student
            }
    return{
        "msg":"student not found"
    }




        
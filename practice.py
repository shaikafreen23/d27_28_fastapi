"""from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def default ():
    return {"data":"welcome to fastapi"}
"""
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def default():
    return {"data":"learning fastapi from chatgpt"}"""
#----------------------------------------------------
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def default():
    return {"data":"currently learning fastapi in pastman"}

@app.get("/student")
def student():
    return {"name":"afreen","age":21}"""
#-------------------------------------------
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/employee")
def employee():
    return{
        "name":"afreen",
        "age":21,
        "work":"data scientist"
    }"""
#------------------ entering no of students
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/students")
def students():
    return[
        {"name":"afreen","age":21,"place":"hyd"},
        {"name":"roopa","age":22,"place":"erra"},
        {"name":"akhila","age":22,"place":"moosapet"}
    ]"""
#------------------------query parameter---
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/search")
def search(name:str,age:int):
    return{
        "student_name":name,
        "stud_age":age
    }"""
#------------------(post method)--------------
"""from fastapi import FastAPI
app = FastAPI()
@app.post("/student")
def add_stud():
    return {"data":"student successfully added to database"}"""
#-------------------------------------------------(user input method)----------
"""from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class student(BaseModel):
    name:str
    age:int
    course:str
@app.post("/student")
def add_stud(student:student):
    return{
        "message":"add student successfully",
        "stud_details":student
        }"""
#-------------------------------------------------
"""from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Student(BaseModel):
    name : str
    age : int
    course : str
@app.post("/student")
def add_stud(student:Student):
    return {"message":"student successfully added",
     "stud_details":student
     }"""
#-------------------------------------------------------
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/products")
def product():
    return{"product name":"BMW","product price":23456789,"product quality":"good"}"""
#---------------------------------------------------
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/employee")
def employee():
    return[
        {"emp_name":"ramu","emp_id":502},
        {"emp_name":"somu","emp_id":503},
        {"emp_name":"ravi","emp_id":2233}
    ]"""
#------------------------------------------(delete method)
"""from fastapi import FastAPI
app = FastAPI()
@app.delete("/student")
def del_stud():
    return{"data":"student data successfully deleted"}
"""
#---------------(curd operation)--------------------------
"""from fastapi import FastAPI
app = FastAPI()
students = [
    {"name":"afreen","age":21,"course":"ds"},
    {"name":"shahin","age":23,"course":"cs"}
]
#reading all students
@app.get("/students")
def get_stud():
    return students
#creating a student
@app.post("/students")
def add_stud():
    student= {"name":"pavithra","age":22,"course":"js"}
    students.append(student)
    return {"data":"student is successfully addaed","data":student}
#updating a student
@app.put("/student")
def update_stud():
    students[0]["age"]=25
    return{"data":"successfully updated","update": students[0]}
#delete a student
@app.delete("/students")
def del_stud():
    students.pop(0)
    return{"message":"student successfully delete"}"""
"""
from fastapi import FastAPI

app = FastAPI()

@app.get("/") #endpoint ne define chestham
def home():
    return {"message": "Welcome Afreen"}"""
#--------------------------------------------
"""from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def default():
    return {"data": "you are welcome"}"""
#----------------------------------------------
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def default():
    return {"data":"first api"}"""
#------------------------------------------
"""from fastapi import FastAPI
app = FastAPI()
@app.get("/students")
def students():
    return [
        {"name":"Afreen","age":21,"course":"ds"},
        {"name":"Shahin","age":23,"course":"cyber security"},
        {"name":"pavithra","age":22,"course":"marriage"}
    ]"""
#-----------------------------(all curd operation)-------------------
"""from fastapi import FastAPI
app = FastAPI()
employees = [
    {"name":"chadu","salary":30000},
    {"name":"basha","salary":400000}
]
#reading
@app.get("/employees")
def get_employees():
    return employees

#adding or creating
@app.post("/employees")
def add_employee():
    employee = {"name":"peer basha","salary":50000}
    return{"data":"employee successfully added","data":employee}
#updating
@app.put("/employees")
def upd_employee():
    employees[1]["salary"]=1000000
    return{"message":"successfully updated","data":employees[0]}
#deleteing
@app.delete("/employees")
def delete_employee():
    employees.pop(0)
    return{"message":"successfully deleted"}"""
#----------------------------------------------


 
from fastapi import FastAPI
app = FastAPI()
friends = [
    {"name":"renu","place":"cpt"},
    {"name":"pavi","place":"pdu"}
]
#reading
@app.get("/friends")
def get_frnd():
    return friends
#creating
@app.post("/friends")
def post_frnd():
    friend = {"name":"shahin","place":"gnt"}
    friends.append(friend)
    return{"message":"succesfully updated","data": friend }
#updating
@app.put("/friends")
def put_frnd():
    friends[1]["place"]="hyd"
    return{"message":"data successfully added","data":friends}
#delete
@app.delete("/friends")
def del_frnd():
    friends.pop(0)
    return{"message":"deleted"}

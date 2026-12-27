
from fastapi import FastAPI
import psycopg2

app = FastAPI()

# PostgreSQL connection
db = psycopg2.connect(
    host="pg-15984c1-afreenshafi98-2eaf.i.aivencloud.com",
    user="avnadmin",
    password="AVNS_tkYyPqpTuYvmZCFmojs",
    database="studentdb",
    port=18707,
    sslmode="require"
)

print("PostgreSQL connected successfully!")


# CREATE
@app.post("/add")
def add_student():
    with db.cursor() as cursor:
        cursor.execute(
            "INSERT INTO students (name, age) VALUES (%s, %s)",
            ("Afreen", 21)
        )
        db.commit()

    return {"message": "Student added"}


# READ
@app.get("/students")
def get_students():
    with db.cursor() as cursor:
        cursor.execute("SELECT * FROM students")
        data = cursor.fetchall()

    return data


# UPDATE
@app.put("/update")
def update_student():
    with db.cursor() as cursor:
        cursor.execute(
            "UPDATE students SET age = 22 WHERE id = 1"
        )
        db.commit()

    return {"message": "Student updated"}


# DELETE
@app.delete("/delete")
def delete_student():
    with db.cursor() as cursor:
        cursor.execute(
            "DELETE FROM students WHERE id = 1"
        )
        db.commit()

    return {"message": "Student deleted"}

# Create students table
with db.cursor() as cursor:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50),
            age INT
        )
    """)
    db.commit()

print("Students table created successfully!")

with db.cursor() as cursor:
    cursor.execute(
        "INSERT INTO students (name, age) VALUES (%s, %s)",
        ("Afreen", 21)
    )
    db.commit()

    with db.cursor() as cursor:
     cursor.execute("SELECT * FROM students")
    print(cursor.fetchall())
# Updated my FastAPI project
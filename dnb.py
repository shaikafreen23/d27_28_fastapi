
from fastapi import FastAPI
import psycopg2
import os

app = FastAPI(title="Student API")


# PostgreSQL connection function
def get_connection():
    return psycopg2.connect(
        host=os.getenv("pg-15984c1-afreenshafi98-2eaf.i.aivencloud.com"),
        user=os.getenv("avnadmin"),
        password=os.getenv("AVNS_tkYyPqpTuYvmZCFmojs"),
        database=os.getenv("defaultdb"),
        port=int(os.getenv("DB_PORT", "18707")),
        sslmode="require"
    )


# Create students table when application starts
@app.on_event("startup")
def create_table():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(50),
                    age INT
                )
            """)
        conn.commit()
        print("Students table created successfully!")
    finally:
        conn.close()


# Welcome page
@app.get("/")
def home():
    return {"msg": "Welcome to the Student API!"}


# CREATE
@app.post("/add")
def add_student():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO students (name, age) VALUES (%s, %s)",
                ("Afreen", 21)
            )
        conn.commit()
        return {"message": "Student added"}
    finally:
        conn.close()


# READ
@app.get("/students")
def get_students():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM students")
            data = cursor.fetchall()
        return data
    finally:
        conn.close()


# UPDATE
@app.put("/update")
def update_student():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE students SET age = 22 WHERE id = 1"
            )
            updated = cursor.rowcount
        conn.commit()
        return {
            "message": "Student updated",
            "rows_updated": updated
        }
    finally:
        conn.close()


# DELETE
@app.delete("/delete")
def delete_student():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM students WHERE id = 1"
            )
            deleted = cursor.rowcount
        conn.commit()
        return {
            "message": "Student deleted",
            "rows_deleted": deleted
        }
    finally:
        conn.close()

from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel, EmailStr

class Student(BaseModel):
    name: str
    email: EmailStr
    course: str

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }
#fetch previous student record
@app.get("/students")
def get_students():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return students
#database connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="college_db"
)
print("Database connected successfully")

#insert student record
@app.post("/students")
def create_student(student: dict):
    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (student["name"], student["email"], student["course"])

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    return {"message": "Student created successfully"}
#update student record
@app.put("/students/{student_id}")
def update_student(student_id: int, student: dict):
    cursor = connection.cursor()

    query = """
    UPDATE students
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (
        student["name"], 
        student["email"], 
        student["course"], 
        student_id
    )

    cursor.execute(query, values)

    connection.commit()

    updated_rows=cursor.rowcount
    cursor.close()

    if updated_rows == 0:
        return {"error": "Student not found"}
    return {"message": "Student updated successfully"}
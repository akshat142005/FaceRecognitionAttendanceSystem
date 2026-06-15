import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akt@0077",
    database="face_attendance"
)

print("Database Connected Successfully")
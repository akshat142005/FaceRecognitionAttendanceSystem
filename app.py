from flask import Flask, render_template, request,send_file
import mysql.connector
import pandas as pd
import subprocess


app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akt@0077",
    database="face_attendance"
)

cursor = db.cursor()

@app.route("/")
def home():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Akt@0077",
        database="face_attendance"
    )

    cursor = conn.cursor()

    # Total Students
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    # Today's Attendance
    cursor.execute("""
        SELECT COUNT(DISTINCT student_id)
        FROM attendance
        WHERE attendance_date = CURDATE()
    """)
    present_today = cursor.fetchone()[0]

    absent_today = total_students - present_today

    conn.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        present_today=present_today,
        absent_today=absent_today
    )

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        student_id = request.form['student_id']
        name = request.form['name']

        sql = """
        INSERT INTO students(student_id, name)
        VALUES(%s, %s)
        """

        values = (student_id, name)

        cursor.execute(sql, values)
        db.commit()

        return "Student Added Successfully"

    return render_template("add_student.html")


@app.route("/attendance", methods=["GET", "POST"])
def attendance():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Akt@0077",
        database="face_attendance"
    )

    cursor = conn.cursor()

    records = []

    if request.method == "POST":

        selected_date = request.form["attendance_date"]

        cursor.execute("""
    SELECT
        s.image_path,
        a.student_id,
        a.name,
        a.attendance_date,
        a.attendance_time,
        a.status
    FROM attendance a
    JOIN students s
    ON a.student_id = s.student_id
    ORDER BY a.attendance_date DESC
"""), (selected_date,)

        records = cursor.fetchall()

    else:

        cursor.execute("""
            SELECT student_id,
                   name,
                   attendance_date,
                   attendance_time,
                   status
            FROM attendance
            ORDER BY attendance_date DESC
        """)

        records = cursor.fetchall()

    conn.close()

    return render_template(
        "attendance.html",
        records=records
    )
@app.route("/download_excel")
def download_excel():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Akt@0077",
        database="face_attendance"
    )

    query = """
    SELECT student_id,
           name,
           attendance_date,
           attendance_time,
           status
    FROM attendance
    """

    df = pd.read_sql(query, conn)

    file_name = "attendance_report.xlsx"

    df.to_excel(file_name, index=False)

    conn.close()

    return send_file(
        file_name,
        as_attachment=True
    )

@app.route("/start_recognition")
def start_recognition():

    subprocess.Popen(
        ["python", "recognize_attendance.py"]
    )

    return """
    <h2>Face Recognition Started</h2>
    <a href="/">Back To Dashboard</a>
    """
if __name__ == '__main__':
    app.run(debug=True)
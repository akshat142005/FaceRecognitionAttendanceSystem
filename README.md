# Face Recognition Attendance System

## 📌 Project Overview

Face Recognition Attendance System is a Python-based application that automatically marks student attendance using facial recognition technology. The system uses OpenCV's LBPH Face Recognizer to identify registered students and stores attendance records in a MySQL database with date and time.

---

## 🚀 Features

* Student Registration
* Face Dataset Collection
* Face Recognition using LBPH Algorithm
* Automatic Attendance Marking
* Duplicate Attendance Prevention
* Attendance Records Management
* Search Attendance by Date
* Dashboard Analytics
* Student Photo Display
* Excel Report Download
* Unknown Face Detection
* MySQL Database Integration
* Responsive Web Interface using Flask

---

## 🛠️ Technologies Used

* Python
* Flask
* OpenCV
* MySQL
* HTML
* CSS
* Pandas
* OpenPyXL
* Git & GitHub

---

## 📂 Project Structure

FaceRecognitionAttendanceSystem/

├── app.py

├── recognize_attendance.py

├── register_face.py

├── train_model.py

├── templates/

│ ├── dashboard.html

│ ├── attendance.html

│ └── add_student.html

├── static/

│ ├── style.css

│ └── student_photos/

├── dataset/

├── trainer.yml

└── README.md

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/akshat142005/FaceRecognitionAttendanceSystem.git
```

### Move to Project Folder

```bash
cd FaceRecognitionAttendanceSystem
```

### Install Dependencies

```bash
pip install flask opencv-contrib-python mysql-connector-python pandas openpyxl
```

---

## 🗄️ Database Setup

Create MySQL Database:

```sql
CREATE DATABASE face_attendance;
```

Create Students Table:

```sql
CREATE TABLE students(
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20) UNIQUE,
    name VARCHAR(100),
    image_path VARCHAR(255)
);
```

Create Attendance Table:

```sql
CREATE TABLE attendance(
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    name VARCHAR(100),
    attendance_date DATE,
    attendance_time TIME,
    status VARCHAR(20)
);
```

---

## ▶️ How to Run

### Start Flask Application

```bash
python app.py
```

Open Browser:

```text
http://127.0.0.1:5000
```

### Add Student

Use the Add Student page and register a student.

### Capture Face Dataset

```bash
python register_face.py
```

### Train Model

```bash
python train_model.py
```

### Start Face Recognition

```bash
python recognize_attendance.py
```

---

## 📊 Dashboard Features

* Total Students Count
* Present Today Count
* Absent Today Count
* Attendance Records
* Excel Report Download

---

## 🔮 Future Enhancements

* Admin Login System
* Attendance Graphs & Analytics
* PDF Report Generation
* Email Notifications
* Cloud Deployment
* Browser-based Camera Access

---

## 👨‍💻 Developer

Akshat Gupta

B.Tech Computer Science Engineering (Data Science)

Oriental Institute of Science and Technology, Bhopal

---

## ⭐ If you like this project

Give this repository a Star on GitHub.

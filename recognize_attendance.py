import cv2
import mysql.connector
from datetime import datetime

print("Program Started")

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akt@0077",
    database="face_attendance"
)

cursor = db.cursor()

# Face Detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Load Trained Model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")

print("Trainer Loaded")

# Start Camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not opened!")
    exit()

print("Camera Opened Successfully")

while True:

    ret, frame = cap.read()

    if not ret:
        print("Frame not received")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]

        student_id, confidence = recognizer.predict(face)

        print(
            "ID:",
            student_id,
            "Confidence:",
            confidence
        )

        # Recognized Face
        if confidence < 85:

            cursor.execute(
                "SELECT name FROM students WHERE student_id=%s",
                (str(student_id),)
            )

            result = cursor.fetchone()

            if result:

                name = result[0]

                # Show Name
                cv2.putText(
                    frame,
                    name,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

                today = datetime.now().date()

                cursor.execute(
                    """
                    SELECT *
                    FROM attendance
                    WHERE student_id=%s
                    AND attendance_date=%s
                    """,
                    (str(student_id), today)
                )

                already_marked = cursor.fetchone()

                if not already_marked:

                    current_time = datetime.now().time()

                    cursor.execute(
                        """
                        INSERT INTO attendance
                        (
                            student_id,
                            name,
                            attendance_date,
                            attendance_time,
                            status
                        )
                        VALUES (%s,%s,%s,%s,%s)
                        """,
                        (
                            str(student_id),
                            name,
                            today,
                            current_time,
                            "Present"
                        )
                    )

                    db.commit()

                    print(
                        f"Attendance Marked: {name}"
                    )

        # Unknown Face
        else:

            cv2.putText(
                frame,
                "Unknown Person",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

        # Draw Rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

    cv2.imshow(
        "Face Recognition Attendance System",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

cursor.close()
db.close()
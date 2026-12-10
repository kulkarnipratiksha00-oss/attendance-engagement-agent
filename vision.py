import cv2
import time
import csv

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)  
PRESENT_AFTER = 5     
first_seen = None
present = False
log = []               
last_log = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    now = time.time()

    if len(faces) > 0:
        if first_seen is None:
            first_seen = now
        if now - first_seen >= PRESENT_AFTER:
            present = True
    else:
        first_seen = None
        present = False

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    status = "PRESENT" if present else "ABSENT"
    cv2.putText(frame, f"Faces: {len(faces)}  Status: {status}",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

    if now - last_log >= 1:
        log.append((time.strftime("%H:%M:%S"), len(faces), status))
        last_log = now

    cv2.imshow("Vision Module", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

with open("attendance_log.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["time", "faces", "status"])
    w.writerows(log)
print("Saved attendance_log.csv")
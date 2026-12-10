import cv2
import time
import csv
import threading
import numpy as np
import sounddevice as sd

SAMPLE_RATE = 16000
WINDOW = 10  # seconds per engagement score

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# ---------- audio (runs in background) ----------
lock = threading.Lock()
levels = []

def audio_callback(indata, frames, t, status):
    vol = float(np.sqrt(np.mean(indata ** 2)))
    with lock:
        levels.append(vol)

# ---------- agent logic ----------
def agent_decision(attention, participation, engagement):
    if attention < 40:
        return "Low attention: ask a question or take a short break"
    if participation < 20:
        return "Low participation: start a quick poll or discussion"
    if engagement >= 70:
        return "Great engagement: continue the current activity"
    return "Moderate engagement: add an interactive example"

# ---------- main ----------
stream = sd.InputStream(samplerate=SAMPLE_RATE, channels=1,
                        blocksize=SAMPLE_RATE // 10,
                        callback=audio_callback)
stream.start()

print("Calibrating mic... stay quiet for 3 seconds")
time.sleep(3)
with lock:
    noise = np.mean(levels) if levels else 0.005
    levels.clear()
threshold = max(noise * 2.5, 0.01)
print("Started! Press q on the video window to stop.")

cap = cv2.VideoCapture(0)  # change to 1 if black screen
log = []
frames_total = 0
frames_face = 0
window_start = time.time()
last_msg = "Collecting data..."
last_scores = (0, 0, 0)

while True:
    ok, frame = cap.read()
    if not ok:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    frames_total += 1
    if len(faces) > 0:
        frames_face += 1
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    if time.time() - window_start >= WINDOW:
        attention = 100 * frames_face / max(frames_total, 1)
        with lock:
            blocks = list(levels)
            levels.clear()
        participation = 100 * sum(v > threshold for v in blocks) / max(len(blocks), 1)
        engagement = 0.6 * attention + 0.4 * participation
        last_msg = agent_decision(attention, participation, engagement)
        last_scores = (round(attention), round(participation), round(engagement))
        log.append((time.strftime("%H:%M:%S"), *last_scores, last_msg))
        print(f"Attention {last_scores[0]}% | Participation {last_scores[1]}% | "
              f"Engagement {last_scores[2]}% -> {last_msg}")
        frames_total = 0
        frames_face = 0
        window_start = time.time()

    cv2.putText(frame, f"Attn {last_scores[0]}%  Part {last_scores[1]}%  Eng {last_scores[2]}%",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    cv2.putText(frame, last_msg[:60], (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    cv2.imshow("Engagement Agent", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
stream.stop()
cv2.destroyAllWindows()

with open("engagement_log.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["time", "attention", "participation", "engagement", "suggestion"])
    w.writerows(log)
print("Saved engagement_log.csv")
import cv2
import os
import csv
from datetime import datetime
from deepface import DeepFace

# ---------------------------
# PERFORMANCE SETTINGS
# ---------------------------
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"   # silence tensorflow logs
FRAME_SKIP = 15                            # process every 15th frame
MIN_FACE_SIZE = 120                        # ignore tiny faces

# ---------------------------
# ATTENDANCE SETUP
# ---------------------------
ATTENDANCE_FILE = "attendance.csv"
marked_names = set()

if not os.path.exists(ATTENDANCE_FILE):
    with open(ATTENDANCE_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Date", "Time"])

def mark_attendance(name):
    if name in marked_names:
        return

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    with open(ATTENDANCE_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, date, time])

    marked_names.add(name)
    print(f"✅ Attendance marked for {name}")

# ---------------------------
# CAMERA
# ---------------------------
cap = cv2.VideoCapture(0)
frame_count = 0

print("🎥 Camera started. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    # Skip frames for speed
    if frame_count % FRAME_SKIP != 0:
        cv2.imshow("Face Recognition Attendance", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
        continue

    try:
        results = DeepFace.find(
            img_path=frame,
            db_path="dataset",
            model_name="ArcFace",
            detector_backend="retinaface",
            enforce_detection=False,
            silent=True
        )

        if len(results) > 0 and len(results[0]) > 0:
            best_match = results[0].iloc[0]
            identity_path = best_match["identity"]

            name = identity_path.split(os.sep)[-2]

            mark_attendance(name)

            # Draw label
            cv2.putText(
                frame,
                f"{name}",
                (30, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

    except Exception:
        pass

    cv2.imshow("Face Recognition Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
print("🛑 Program stopped.")

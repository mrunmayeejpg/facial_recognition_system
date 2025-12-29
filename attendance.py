import csv
import os
from datetime import datetime

ATTENDANCE_FOLDER = "attendance"

if not os.path.exists(ATTENDANCE_FOLDER):
    os.makedirs(ATTENDANCE_FOLDER)

def mark_attendance(name):
    today = datetime.now().strftime("%Y-%m-%d")
    file_path = f"{ATTENDANCE_FOLDER}/{today}.csv"

    already_marked = False

    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row and row[0] == name:
                    already_marked = True
                    break

    if not already_marked:
        with open(file_path, "a", newline="") as file:
            writer = csv.writer(file)

            if os.stat(file_path).st_size == 0:
                writer.writerow(["Name", "Date", "Time"])

            now = datetime.now().strftime("%H:%M:%S")
            writer.writerow([name, today, now])
            print(f"Attendance marked for {name}")

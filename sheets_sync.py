import gspread
from oauth2client.service_account import ServiceAccountCredentials
import csv
import os
from datetime import date

ATTENDANCE_FOLDER = "attendance"
SHEET_NAME = "AI Face Attendance"

def sync_to_sheets():
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json", scope
    )
    client = gspread.authorize(creds)

    sheet = client.open(SHEET_NAME).sheet1

    today = date.today().strftime("%Y-%m-%d")
    csv_file = f"{ATTENDANCE_FOLDER}/{today}.csv"

    if not os.path.exists(csv_file):
        print("No attendance file to sync")
        return

    existing_data = sheet.get_all_values()

    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header

        for row in reader:
            if row not in existing_data:
                sheet.append_row(row)
                print(f"Synced: {row}")

    print("Google Sheets sync complete")

if __name__ == "__main__":
    sync_to_sheets()

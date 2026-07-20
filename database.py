import json
import os

PEOPLE_FILE = "people.json"
ATTENDANCE_FILE = "attendance.json"


def load_people():
    if not os.path.exists(PEOPLE_FILE):
        return []

    with open(PEOPLE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_people(data):
    with open(PEOPLE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_attendance():
    if not os.path.exists(ATTENDANCE_FILE):
        return {}

    with open(ATTENDANCE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_attendance(data):
    with open(ATTENDANCE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
import json
import os
from openpyxl import Workbook


def create_excel():

    if not os.path.exists("attendance.json"):
        return


    with open("attendance.json", "r", encoding="utf-8") as f:
        data = json.load(f)


    wb = Workbook()

    ws = wb.active
    ws.title = "Attendance"


    ws.append([
        "Date",
        "Name",
        "Status"
    ])


    for date, people in data.items():

        for name, status in people.items():

            ws.append([
                date,
                name,
                status
            ])


    wb.save("Neshat_Attendance.xlsx")
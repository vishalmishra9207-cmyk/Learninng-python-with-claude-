from openpyxl import Workbook, load_workbook

from pathlib import Path

from openpyxl.styles import Font


import csv 
import requests
from docx import document

import json

xlsx_file = "students.xlsx"

wb = Workbook()
ws = wb.active
ws.title = "Students"

ws.append(["name", "marks", "city"])
ws.append(["Rahul", 85, "Delhi"])
ws.append(["Priya", 92, "Mumbai"])
ws.append(["Amit", 78, "Jaipur"])
ws.append(["Sneha", 81, "Pune"])

wb.save(xlsx_file)

wb2 = load_workbook(xlsx_file)
sheet = wb2["Students"]

total_marks = 0
count = 0

for name, marks, city in sheet.iter_rows(min_row=2, values_only=True):
    print(f"{name} scored {marks}")
    total_marks += marks
    count += 1

print("Average marks of class:", total_marks / count)


src = "students.xlsx"
out = "students_avg.xlsx"

wb = load_workbook(src)
ws = wb["Students"]
ws.append(["Average", "=AVERAGE(B2:B5)"])
wb.save(out)

print(load_workbook(out)["Students"]["B6"].value)
print(load_workbook(out, data_only=True)["Students"]["B6"].value)

print(Path(out).resolve())


# src = "students.xlsx"
# out = "students_formatted.xlsx"

# wb = load_workbook(src)
# ws = wb["Students"]

# for cell in ws[1]:
#     cell.font = Font(bold=True)

# ws.column_dimensions["A"].width = 20
# wb.save(out)

# print(Path(out).resolve())

src = "students.xlsx"
out = "students_summary.xlsx"

wb = load_workbook(src)
ws = wb["Students"]

marks_list = []
for row in ws.iter_rows(min_row=2, values_only=True):
    marks_list.append(row[1])

summary = wb.create_sheet("Summary")
summary.append(["Total students", len(marks_list)])
summary.append(["Highest marks", max(marks_list)])

wb.save(out)

from openpyxl import Workbook
from openpyxl.styles import Font

def save_xlsx(data, xlsx_path):
    wb = Workbook()
    ws = wb.active

    headers = list(data[0].keys())
    ws.append(headers)

    for cell in ws[1]:
        cell.font = Font(bold=True)

    for item in data:
        row = []
        for key in headers:
            row.append(item[key])
        ws.append(row)

    wb.save(xlsx_path)

test_data = [
    {"name": "A", "email": "a@x.com", "city": "Delhi"},
    {"name": "B", "email": "b@x.com", "city": "Pune"},
]
save_xlsx(test_data, "test_users.xlsx")
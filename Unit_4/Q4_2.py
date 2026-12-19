# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
from statistics import mean
from html import escape

folder = Path(__file__).resolve().parent
fields = ["ID", "Name", "Branch", "Score", "Status"]
sample = [
    (1, "Aman", "CSE", 85), (2, "Priya", "DS", 92),
    (3, "Rohan", "IT", 56), (4, "Neha", "DS", 78),
    (5, "Karan", "CSE", 35), (6, "Anjali", "IT", 74),
    (7, "Rahul", "DS", 66), (8, "Simran", "CSE", 88),
    (9, "Vivek", "IT", 39), (10, "Pooja", "DS", 81),
    (11, "Riya", "CSE", 59), (12, "Arjun", "IT", 95)
]

with open(folder / "students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(fields)
    for student in sample:
        writer.writerow((*student, "Pass" if student[3] >= 40 else "Fail"))

with open(folder / "students.csv", "r", newline="", encoding="utf-8") as file:
    records = list(csv.DictReader(file))

for record in records:
    record["ID"] = int(record["ID"])
    record["Score"] = int(record["Score"])

scores = [record["Score"] for record in records]
summary = {
    "mean": round(mean(scores), 2),
    "min": min(scores),
    "max": max(scores),
    "count_per_branch": dict(Counter(record["Branch"] for record in records))
}
cleaned = [record for record in records if record["Score"] >= 60]

with open(folder / "cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump({"summary": summary, "students": cleaned}, file, indent=4)

root = ET.Element("student_report")
stats = ET.SubElement(root, "summary")
for key in ("mean", "min", "max"):
    ET.SubElement(stats, key).text = str(summary[key])
groups = ET.SubElement(stats, "count_per_branch")
for branch, count in summary["count_per_branch"].items():
    ET.SubElement(groups, "branch", name=branch).text = str(count)

students = ET.SubElement(root, "students")
for record in cleaned:
    student = ET.SubElement(students, "student")
    for field in fields:
        ET.SubElement(student, field).text = str(record[field])
ET.indent(root)
ET.ElementTree(root).write(folder / "cleaned_students.xml", encoding="utf-8", xml_declaration=True)

headers = "".join(f"<th>{field}</th>" for field in fields)
rows = "".join("<tr>" + "".join(f"<td>{escape(str(record[field]))}</td>" for field in fields) + "</tr>" for record in cleaned)
group_text = ", ".join(f"{branch}: {count}" for branch, count in summary["count_per_branch"].items())
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Student Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; color: #222; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #ccc; padding: 10px; text-align: left; }}
th {{ background: #24476b; color: white; }}
tr:nth-child(even) {{ background: #edf3f8; }}
</style>
</head>
<body>
<h1>Student Report (Score &gt;= 60)</h1>
<p>Mean: {summary['mean']} | Minimum: {summary['min']} | Maximum: {summary['max']}</p>
<p>Branch counts: {group_text}</p>
<table><thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table>
</body>
</html>"""

with open(folder / "students_report.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Summary:", summary)
print("Filtered records:", len(cleaned))
print("JSON, XML and HTML reports saved.")

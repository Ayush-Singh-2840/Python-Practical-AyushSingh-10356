# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 4
# Question: 4.1

from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter
import re

folder = Path(__file__).resolve().parent
log_file = folder / "server.log"
entries = [
    ("INFO", "Server started"),
    ("INFO", "User logged in"),
    ("WARNING", "High memory usage"),
    ("INFO", "Request completed"),
    ("ERROR", "Database connection failed"),
    ("INFO", "User logged in"),
    ("WARNING", "Slow database response"),
    ("INFO", "Request completed"),
    ("ERROR", "Request timeout"),
    ("INFO", "Backup started"),
    ("INFO", "Backup completed"),
    ("WARNING", "High CPU usage"),
    ("INFO", "User logged out"),
    ("ERROR", "File not found"),
    ("INFO", "Request completed"),
    ("WARNING", "High memory usage"),
    ("INFO", "User logged in"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Server restarted"),
    ("INFO", "Request completed")
]

start = datetime(2026, 12, 19, 10, 0)
with open(log_file, "w", encoding="utf-8") as file:
    for i, (level, message) in enumerate(entries):
        timestamp = start + timedelta(minutes=i)
        file.write(f"{timestamp:%Y-%m-%d %H:%M:%S} {level} {message}\n")

with open(log_file, "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()
severity = Counter(line.split(maxsplit=3)[2] for line in lines)
message_words = re.findall(r"[A-Za-z]+", " ".join(line.split(maxsplit=3)[3] for line in lines).lower())
top_words = Counter(message_words).most_common(5)

report = [
    "SERVER LOG ANALYSIS",
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {len(content)}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    "Top 5 most frequent message words:"
]
for word, count in top_words:
    report.append(f"{word}: {count}")

report_text = "\n".join(report) + "\n"
with open(folder / "report.txt", "w", encoding="utf-8") as file:
    file.write(report_text)

with open(folder / "audit.txt", "a", encoding="utf-8") as file:
    file.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - Analysis completed\n")

print(report_text)

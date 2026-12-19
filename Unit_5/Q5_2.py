# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

folder = Path(__file__).resolve().parent
subjects = ["Python", "DSA", "DBMS", "Statistics", "English"]
rng = np.random.default_rng(42)
levels = [95, 93, 91, 86, 85, 83, 80, 78, 76, 75, 72, 70, 68, 65, 64, 62, 59, 53, 50, 48, 44, 37, 32, 28]
marks = [np.clip(level + rng.integers(-5, 6, size=5), 0, 100) for level in levels]
df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Student", [f"Student {i:02}" for i in range(1, len(df) + 1)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(folder / "student_performance.csv", index=False)
averages = df[subjects].mean()
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
counts = counts[counts > 0]

plt.style.use("seaborn-v0_8-whitegrid")
colors = ["#277da1", "#43aa8b", "#f9c74f", "#f9844a", "#577590"]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=colors, label="Mean marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks by Subject", xlabel="Subject", ylabel="Average marks", ylim=(0, 100))
ax.legend()
ax.grid(axis="y", alpha=0.3)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(folder / "subject_averages.png", dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 5))
explode = [0.10 if g == counts.idxmax() else 0 for g in counts.index]
wedges, _, _ = ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", explode=explode,
                      colors=colors[:len(counts)], startangle=90, wedgeprops={"edgecolor": "white"})
ax.set_title("Grade Distribution")
ax.legend(wedges, [f"Grade {g}: {counts[g]} students" for g in counts.index], loc="center left", bbox_to_anchor=(1, 0.5))
fig.tight_layout()
fig.savefig(folder / "grade_distribution.png", dpi=300, bbox_inches="tight")
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=np.arange(0, 101, 10), color="#277da1", edgecolor="white", label="Students")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage (%)", ylabel="Number of students", xlim=(0, 100))
ax.set_xticks(range(0, 101, 10))
ax.legend()
ax.grid(axis="y", alpha=0.3)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(folder / "percentage_histogram.png", dpi=300)
plt.close(fig)

print(df.to_string(index=False))
print("\nSubject averages:\n", averages)
print("\nGrade distribution:\n", counts)
print("Three charts saved.")

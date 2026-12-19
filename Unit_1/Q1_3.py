# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 1
# Question: 1.3

def read_count():
    while True:
        try:
            count = int(input("Enter number of students: "))
            if count > 0:
                return count
        except ValueError:
            pass
        print("Enter a positive integer.")

def get_grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"

students = ()
for i in range(read_count()):
    roll_no = input("Roll number: ")
    name = input("Name: ")
    while True:
        try:
            marks = tuple(map(float, input("Enter 4 subject marks: ").split()))
            if len(marks) == 4 and all(0 <= m <= 100 for m in marks):
                break
        except ValueError:
            pass
        print("Enter four marks between 0 and 100.")
    students += ((roll_no, name, marks),)

results = ()
subject_totals = [0] * 4
pass_count = 0

print(f"\n{'Roll':<12}{'Name':<20}{'Total':>10}{'Percent':>12}{'Grade':>8}")
for roll, name, (m1, m2, m3, m4) in students:
    marks = (m1, m2, m3, m4)
    total = sum(marks)
    percent = total / 4
    grade = get_grade(percent)
    results += ((name, percent),)
    print(f"{roll:<12}{name:<20}{total:>10.2f}{percent:>11.2f}%{grade:>8}")
    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    if all(mark >= 40 for mark in marks):
        pass_count += 1

ranked = tuple(sorted(results, key=lambda x: x[1], reverse=True))
print("\nTopper:", ranked[0])
print("Lowest scorer:", ranked[-1])
for j, total in enumerate(subject_totals, 1):
    print(f"Subject {j} average: {total / len(students):.2f}")
print("Passing all subjects:", pass_count)
print("Ranked names:", tuple(name for name, percent in ranked))

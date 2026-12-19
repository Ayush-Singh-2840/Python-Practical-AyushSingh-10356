# Python Programming Practical Assignment

A unit-wise collection of Python programs covering fundamentals, functional programming, object-oriented programming, file handling, data manipulation and visualization.

## Student Information

| Details | Information |
| --- | --- |
| Name | Ayush Singh |
| ERP / Roll Number | 10356 |
| Section | J |
| Programme | B.Tech CSE (Data Science) |
| Subject | Python Programming |
| Units Covered | 5 |
| Programs Attempted | 10 (2 from each unit) |
| Assessment | 10 marks (1 mark per program) |

## Practical Index

| Unit | Question | Practical Title | Source Code |
| --- | --- | --- | --- |
| 1 | 1.2 | Text Forensics & Password Policy Auditor | [Q1_2.py](Unit_1/Q1_2.py) |
| 1 | 1.3 | Immutable Student Gradebook Analytics | [Q1_3.py](Unit_1/Q1_3.py) |
| 2 | 2.2 | Functional Data Pipeline & Recursive Toolkit | [Q2_2.py](Unit_2/Q2_2.py) |
| 2 | 2.3 | Fault-Tolerant Scientific Calculator & Logger | [Q2_3.py](Unit_2/Q2_3.py) |
| 3 | 3.1 | Multi-Account Banking Application | [Q3_1.py](Unit_3/Q3_1.py) |
| 3 | 3.2 | University Employee & Payroll System | [Q3_2.py](Unit_3/Q3_2.py) |
| 4 | 4.1 | Multi-File Log Analyzer & Report Generator | [Q4_1.py](Unit_4/Q4_1.py) |
| 4 | 4.2 | Structured Data ETL Pipeline (CSV to JSON & XML) | [Q4_2.py](Unit_4/Q4_2.py) |
| 5 | 5.1 | End-to-End Sales Data Cleaning & Aggregation | [Q5_1.py](Unit_5/Q5_1.py) |
| 5 | 5.2 | Multi-Chart Student Performance Report | [Q5_2.py](Unit_5/Q5_2.py) |

---

## Unit 1 – Python Fundamentals, Strings & Tuples

### Question 1.2 – Text Forensics & Password Policy Auditor

**Problem statement:** Accept a paragraph and candidate password. Analyze the text using string operations and evaluate the password against five security rules.

**Implementation:**
- Counts words, sentences, uppercase and lowercase letters, digits, special characters and spaces.
- Finds palindrome words, reverses words and masks email addresses and phone numbers in a preview.
- Checks password length (at least 10 characters), mixed case, digit, symbol and absence of whitespace; reports a strength score out of 5.

**Concepts:** Strings, slicing, string methods, regular expressions, conditions and loops.

[View source code](Unit_1/Q1_2.py) · Run: `python Unit_1/Q1_2.py`

### Question 1.3 – Immutable Student Gradebook Analytics

**Problem statement:** Store details of N students in nested tuples, calculate their marks and grades, and generate a class performance report.

**Implementation:**
- Accepts roll number, name and four subject marks for each student.
- Uses tuple packing/unpacking to calculate total, percentage and grade (A/B/C/D/F).
- Displays class topper, lowest scorer, subject averages, count of students passing every subject, and a ranked tuple of student names.
- Validates the number of students and marks (0–100).

**Concepts:** Nested tuples, immutability, unpacking, loops and formatted output.

[View source code](Unit_1/Q1_3.py) · Run: `python Unit_1/Q1_3.py`

## Unit 2 – Python Collections, Modules & Functions

### Question 2.2 – Functional Data Pipeline & Recursive Toolkit

**Problem statement:** Develop a menu-driven utility using recursive functions, function arguments, scope and functional tools to process user-entered numerical data.

**Implementation:**
- Recursive Fibonacci sequence, factorial, list sum and binary search.
- Demonstrates keyword arguments, default arguments, local variables and a global operation counter.
- Removes negative numbers using filter(), extracts even numbers, computes squares with map() and lambda, and calculates discounted values.

**Concepts:** Recursion, functions, scope, lists, lambda, map(), filter() and input validation.

[View source code](Unit_2/Q2_2.py) · Run: `python Unit_2/Q2_2.py`

### Question 2.3 – Fault-Tolerant Scientific Calculator & Logger

**Problem statement:** Create a scientific calculator that performs mathematical operations safely and maintains a history of successful calculations.

**Implementation:**
- Supports addition, subtraction, multiplication, division, powers, square root, natural logarithm and sine, cosine and tangent (angles in degrees).
- Handles invalid values, division by zero, overflow and a custom NegativeSqrtError.
- Uses try-except-else-finally, stores valid calculations in history and prints an audit status for each attempted calculation.

**Concepts:** Functions, math module, exceptions, custom exceptions, lists and dictionaries.

[View source code](Unit_2/Q2_3.py) · Run: `python Unit_2/Q2_3.py`

## Unit 3 – Object-Oriented Programming in Python

### Question 3.1 – Multi-Account Banking Application

**Problem statement:** Design a BankAccount class and an interactive application capable of managing multiple bank accounts and transactions.

**Implementation:**
- Uses private balance, protected account number and transaction history.
- Creates accounts, processes deposits and withdrawals, and transfers funds between accounts with insufficient-balance protection.
- Uses a class method to update the bank interest rate and a static method to validate 10-digit account numbers.
- Tracks total accounts and displays balance and transaction details.

**Concepts:** Classes, constructors, encapsulation, class variables, class methods and static methods.

[View source code](Unit_3/Q3_1.py) · Run: `python Unit_3/Q3_1.py`

### Question 3.2 – University Employee & Payroll System

**Problem statement:** Create an Employee base class with specialized subclasses for full-time employees, part-time employees and interns. Calculate monthly salaries and total payroll expenditure.

**Implementation:**
- FullTimeEmployee: base salary + HRA + DA + bonus.
- PartTimeEmployee: hourly rate multiplied by hours worked.
- Intern: stipend multiplied by attendance factor.
- Stores mixed employee objects in a list and generates a formatted payroll report using polymorphic salary calculations.

**Concepts:** Inheritance, method overriding, polymorphism, constructors and objects.

[View source code](Unit_3/Q3_2.py) · Run: `python Unit_3/Q3_2.py`

## Unit 4 – File Handling & Introduction to NumPy

### Question 4.1 – Multi-File Log Analyzer & Report Generator

**Problem statement:** Generate a sample server log with timestamps and severity levels, analyze its contents and save a summary report and execution audit.

**Implementation:**
- Generates 20 log entries containing INFO, WARNING and ERROR messages.
- Calculates line, word, character and severity counts, and identifies the top five frequent message words.
- Writes a formatted report and appends the execution timestamp to an audit file.

**Concepts:** File modes (read, write, append), context managers, Counter and datetime.

[View source code](Unit_4/Q4_1.py) · Run: `python Unit_4/Q4_1.py`

**Output files:** [server.log](Unit_4/server.log) · [report.txt](Unit_4/report.txt) · [audit.txt](Unit_4/audit.txt)

### Question 4.2 – Structured Data ETL Pipeline (CSV to JSON & XML)

**Problem statement:** Create a CSV dataset with at least 10 student records, compute summary statistics, filter the data using a threshold and export the results into JSON, XML and HTML formats.

**Implementation:**
- Generates 12 sample student records with ID, Name, Branch, Score and Status.
- Computes mean, minimum, maximum and record count by branch.
- Filters students with scores of 60 or above and exports structured reports in three formats.

**Concepts:** CSV, JSON, XML, HTML, file handling, statistics and data filtering.

[View source code](Unit_4/Q4_2.py) · Run: `python Unit_4/Q4_2.py`

**Input and outputs:** [students.csv](Unit_4/students.csv) · [cleaned_students.json](Unit_4/cleaned_students.json) · [cleaned_students.xml](Unit_4/cleaned_students.xml) · [students_report.html](Unit_4/students_report.html)

## Unit 5 – Data Manipulation & Visualization using Pandas & Matplotlib

### Question 5.1 – End-to-End Sales Data Cleaning & Aggregation

**Problem statement:** Create a sales DataFrame containing at least 15 transactions, intentional missing values and two duplicate rows. Clean the data, calculate total sales and generate grouped summaries.

**Implementation:**
- Creates 15 distinct sales transactions plus 2 duplicates, removes duplicates and fills missing numerical and categorical values using median and mode.
- Computes Total_Sales using aligned Pandas Series arithmetic.
- Demonstrates loc and iloc filtering, groupby aggregation (sum, mean and count) by Region and Category, and descriptive statistics.

**Concepts:** NumPy, Pandas DataFrame, Series alignment, missing data, indexing and aggregation.

[View source code](Unit_5/Q5_1.py) · Run: `python Unit_5/Q5_1.py`

**Datasets and reports:** [Raw sales](Unit_5/sales_raw.csv) · [Cleaned sales](Unit_5/sales_cleaned.csv) · [Region summary](Unit_5/region_summary.csv) · [Category summary](Unit_5/category_summary.csv) · [Statistics](Unit_5/sales_statistics.csv)

### Question 5.2 – Multi-Chart Student Performance Report

**Problem statement:** Analyze the performance of at least 20 students across five subjects using Pandas, then visualize subject averages, grade distribution and overall percentages with three high-resolution charts.

**Implementation:**
- Generates a sample dataset of 24 students across Python, DSA, DBMS, Statistics and English.
- Calculates subject averages, student totals, percentages and grade categories.
- Creates a colored bar chart with value labels, an exploded pie chart showing grade percentages and a histogram of overall percentages.
- Saves all three charts as 300 DPI PNG files.

**Concepts:** Pandas, NumPy, Matplotlib, data aggregation and visualization.

[View source code](Unit_5/Q5_2.py) · Run: `python Unit_5/Q5_2.py` · [Student performance CSV](Unit_5/student_performance.csv)

#### Generated Charts

| Subject Averages | Grade Distribution |
| --- | --- |
| ![Subject averages bar chart](Unit_5/subject_averages.png) | ![Grade distribution pie chart](Unit_5/grade_distribution.png) |

**Percentage Distribution**

![Overall percentage histogram](Unit_5/percentage_histogram.png)

---

## Repository Structure

```text
Python-Practical-AyushSingh-10356/
├── README.md
├── requirements.txt
├── Unit_1/  (2 Python programs)
├── Unit_2/  (2 Python programs)
├── Unit_3/  (2 Python programs)
├── Unit_4/  (2 Python programs + input/output files)
└── Unit_5/  (2 Python programs + datasets + 3 charts)
```

## How to Run the Programs

1. Install Python 3 and open a terminal in the repository folder.
2. Install the libraries listed in the requirements file:

   ```bash
   pip install -r requirements.txt
   ```

3. Execute any practical using its run command. Example:

   ```bash
   python Unit_1/Q1_2.py
   ```

4. Follow the prompts for interactive programs. Units 4 and 5 generate their input/output files inside their respective folders.

## Assessment Notes

- All ten programs were executed with sample data during preparation.
- Sample datasets and chart images are included for evaluation.
- Demonstration grading thresholds used in Questions 1.3 and 5.2: A (90+), B (75–89.99), C (60–74.99), D (40–59.99), F (below 40). These are implementation assumptions, not a university grading policy.
- Each Python source file begins with name, ERP, section, unit and question number.

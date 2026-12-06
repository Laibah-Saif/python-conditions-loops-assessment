"""
Student Scholarship Eligibility System
Topic: Conditional statements (if, elif, else)

Checks whether a student qualifies for a university scholarship
based on marks, attendance and monthly family income.
"""

# ---- Eligibility rules (kept in one place so they are easy to change) ----
MIN_MARKS = 80          # minimum marks (%)
MIN_ATTENDANCE = 85     # minimum attendance (%)
MAX_INCOME = 50000      # maximum monthly family income (Rs.)
FULL_SCHOLARSHIP_MARKS = 90

print("=" * 50)
print("   UNIVERSITY SCHOLARSHIP ELIGIBILITY SYSTEM")
print("=" * 50)

# ---- Input with validation ----

# Name: must not be empty (spaces only also counts as empty)
while True:
    student_name = input("Enter student name: ").strip()
    if student_name == "":
        print("  Error: name cannot be empty. Try again.")
    else:
        break

# Marks: must be a number between 0 and 100
while True:
    try:
        marks = float(input("Enter marks (%): "))
        if marks < 0 or marks > 100:
            print("  Error: marks must be between 0 and 100.")
        else:
            break
    except ValueError:
        print("  Error: please enter a valid number.")

# Attendance: must be a number between 0 and 100
while True:
    try:
        attendance = float(input("Enter attendance (%): "))
        if attendance < 0 or attendance > 100:
            print("  Error: attendance must be between 0 and 100.")
        else:
            break
    except ValueError:
        print("  Error: please enter a valid number.")

# Income: must be a number that is not negative
while True:
    try:
        income = float(input("Enter monthly family income (Rs.): "))
        if income < 0:
            print("  Error: income cannot be negative.")
        else:
            break
    except ValueError:
        print("  Error: please enter a valid number.")

# ---- Eligibility check: collect every reason the student fails ----
reasons = []

if marks < MIN_MARKS:
    reasons.append(f"Marks {marks:.1f}% are below the required {MIN_MARKS}%.")

if attendance < MIN_ATTENDANCE:
    reasons.append(f"Attendance {attendance:.1f}% is below the required {MIN_ATTENDANCE}%.")

if income > MAX_INCOME:
    reasons.append(f"Monthly family income Rs. {income:,.0f} is above the limit of Rs. {MAX_INCOME:,}.")

# ---- Decide the result ----
if len(reasons) == 0:
    status = "ELIGIBLE"
    # Scholarship type depends on marks
    if marks >= FULL_SCHOLARSHIP_MARKS:
        scholarship = "Full Scholarship"
    elif marks >= MIN_MARKS:
        scholarship = "Partial Scholarship"
    else:
        scholarship = "None"   # cannot happen here, kept as a safe default
else:
    status = "NOT ELIGIBLE"
    scholarship = "None"

# ---- Report ----
print()
print("=" * 50)
print("        SCHOLARSHIP EVALUATION REPORT")
print("=" * 50)
print(f"Student Name      : {student_name}")
print(f"Marks             : {marks:.1f}%")
print(f"Attendance        : {attendance:.1f}%")
print(f"Monthly Income    : Rs. {income:,.0f}")
print("-" * 50)
print(f"Status            : {status}")
print(f"Scholarship       : {scholarship}")

if status == "NOT ELIGIBLE":
    print("Reason(s):")
    for number, reason in enumerate(reasons, start=1):
        print(f"  {number}. {reason}")
print("=" * 50)

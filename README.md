# Python Conditions and Loops Assessment

## 1. Project Title and Overview

**Python Conditions and Loops Assessment** contains two separate console programs written in Python:

1. **Student Scholarship Eligibility System** (conditional statements)
2. **Smart Pharmacy Inventory and Sales System** (loops)

Both programs take input from the user, validate it, process it and print a clear report.

## 2. Description of Both Programs

### Task 1: `student_scholarship_system.py`
Checks whether a student can get a university scholarship.

- Asks for name, marks (%), attendance (%) and monthly family income.
- Validation: name must not be empty, marks and attendance must be 0-100, income must not be negative. Letters or blank values are rejected and the question is asked again.
- Eligibility rules: marks >= 80%, attendance >= 85%, income <= Rs. 50,000.
- Eligible: marks 90% or above gets a **Full Scholarship**, marks 80-89% gets a **Partial Scholarship**.
- Not eligible: every failed rule is listed as a reason (one, two or all three).
- Prints a complete evaluation report.

### Task 2: `pharmacy_inventory_system.py`
Processes medicines and calculates daily revenue.

- Asks how many medicines to process, then uses a `for` loop with `range()`.
- For each medicine asks for name, stock, price per unit and quantity sold.
- Quantity sold cannot be more than stock; the user is asked again if it is.
- Calculates sale amount (`quantity * price`) and remaining stock.
- Shows a **low-stock warning** if remaining stock is below 10.
- Uses an accumulator for total revenue and counters for medicines processed and medicines needing restock.
- Prints a final report with medicines processed, total revenue and medicines needing restock.

## 3. Python Concepts Used

| Concept | Where |
|---|---|
| Variables and constants | Both programs (`MIN_MARKS`, `LOW_STOCK_LIMIT`, etc.) |
| `input()` and `print()` | Both programs |
| Type conversion (`int()`, `float()`) | Both programs |
| `if` / `elif` / `else` | Scholarship type, eligibility checks, low-stock check |
| Comparison and logical operators | Marks, attendance, income and stock checks |
| Arithmetic operators | `quantity * price`, `stock - quantity_sold`, `+=` |
| `while True` with `break` | Re-asking until the input is valid |
| `try` / `except ValueError` | Handling text entered instead of numbers |
| `for` loop with `range()` | Processing each medicine |
| Accumulator | `total_revenue += sale_amount` |
| Counters | `medicines_processed`, `restock_count` |
| Lists and `enumerate()` | Collecting and numbering rejection reasons |
| f-strings and formatting | Reports (`:,.2f`, `:.1f`) |

## 4. How to Run

Requires Python 3.8 or newer.

```bash
git clone https://github.com/Laibah-Saif/python-conditions-loops-assessment.git
cd python-conditions-loops-assessment

python student_scholarship_system.py
python pharmacy_inventory_system.py
```

On some systems use `python3` instead of `python`.

## 5. Sample Input and Output

### Task 1: Scholarship System (eligible, partial)

```text
==================================================
   UNIVERSITY SCHOLARSHIP ELIGIBILITY SYSTEM
==================================================
Enter student name: Bilal Ahmed
Enter marks (%): 84.5
Enter attendance (%): 88
Enter monthly family income (Rs.): 50000

==================================================
        SCHOLARSHIP EVALUATION REPORT
==================================================
Student Name      : Bilal Ahmed
Marks             : 84.5%
Attendance        : 88.0%
Monthly Income    : Rs. 50,000
--------------------------------------------------
Status            : ELIGIBLE
Scholarship       : Partial Scholarship
==================================================
```

### Task 1: Scholarship System (not eligible)

```text
Enter student name: Sara Malik
Enter marks (%): 72
Enter attendance (%): 80
Enter monthly family income (Rs.): 75000

==================================================
        SCHOLARSHIP EVALUATION REPORT
==================================================
Student Name      : Sara Malik
Marks             : 72.0%
Attendance        : 80.0%
Monthly Income    : Rs. 75,000
--------------------------------------------------
Status            : NOT ELIGIBLE
Scholarship       : None
Reason(s):
  1. Marks 72.0% are below the required 80%.
  2. Attendance 80.0% is below the required 85%.
  3. Monthly family income Rs. 75,000 is above the limit of Rs. 50,000.
==================================================
```

### Task 2: Pharmacy System

```text
==================================================
   SMART PHARMACY INVENTORY AND SALES SYSTEM
==================================================
How many medicines do you want to process? 3

--- Medicine 1 of 3 ---
Medicine name: Panadol
Stock available: 100
Price per unit (Rs.): 12.5
Quantity sold: 30
Sale amount     : Rs. 375.00
Remaining stock : 70

--- Medicine 2 of 3 ---
Medicine name: Amoxil
Stock available: 25
Price per unit (Rs.): 80
Quantity sold: 20
Sale amount     : Rs. 1,600.00
Remaining stock : 5
  WARNING: Low stock for Amoxil! Needs restocking.

--- Medicine 3 of 3 ---
Medicine name: Brufen
Stock available: 40
Price per unit (Rs.): 15
Quantity sold: 32
Sale amount     : Rs. 480.00
Remaining stock : 8
  WARNING: Low stock for Brufen! Needs restocking.

==================================================
          DAILY PHARMACY REPORT
==================================================
Medicines processed         : 3
Total revenue               : Rs. 2,455.00
Medicines needing restock   : 2
==================================================
```

## 6. Unit Cases and Test Cases with Results

All tests were run by feeding the inputs to the programs. **Result: all tests passed.**

### Task 1: Scholarship System

| # | Test Case | Input (name, marks, attendance, income) | Expected | Actual | Result |
|---|---|---|---|---|---|
| S1 | Full scholarship | Ayesha Khan, 92, 90, 35000 | Eligible, Full | Eligible, Full Scholarship | Pass |
| S2 | Partial scholarship | Bilal Ahmed, 84.5, 88, 50000 | Eligible, Partial | Eligible, Partial Scholarship | Pass |
| S3 | All rules fail | Sara Malik, 72, 80, 75000 | Not eligible, 3 reasons | Not eligible, 3 reasons listed | Pass |
| S4 | Boundary values | Zain Ali, 80, 85, 50000 | Eligible, Partial | Eligible, Partial Scholarship | Pass |
| S5 | Only income fails | Noor Fatima, 95, 95, 50001 | Not eligible, 1 reason (income) | Not eligible, income reason only | Pass |
| S6 | Invalid input | Empty name, `abc`, 105, -5, 101, `x`, -100 | Each bad value rejected and re-asked | All rejected, then accepted 81, 86, 20000 | Pass |

### Task 2: Pharmacy System

| # | Test Case | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| P1 | Normal run, 3 medicines | Panadol 100/12.5/30, Amoxil 25/80/20, Brufen 40/15/32 | Revenue Rs. 2,455, restock 2 | Revenue Rs. 2,455.00, restock 2 | Pass |
| P2 | Low-stock boundary | Insulin 20/500/10 (remaining 10), Syrup 10/120/0 (remaining 10) | No warning at exactly 10, revenue Rs. 5,000 | No warnings, revenue Rs. 5,000.00, restock 0 | Pass |
| P3 | Quantity more than stock | Stock 20, quantity 30 | Error and re-ask | "only 20 units in stock", asked again | Pass |
| P4 | Invalid count | `0`, `abc` | Rejected and re-asked | Both rejected | Pass |
| P5 | Invalid values | Empty name, stock -5, price 0, quantity `x` | Each rejected and re-asked | All rejected, then valid values accepted | Pass |
| P6 | Zero sale | Quantity sold 0 | Sale amount 0, stock unchanged | Rs. 0.00, remaining stock unchanged | Pass |

## 7. Author Details

- **Git Username:** Laibah-Saif
- **Email:** laibahsaifdev@gmail.com

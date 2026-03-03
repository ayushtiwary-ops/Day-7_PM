# Day 7 PM — Variables, Data Types & Git

**IIT Gandhinagar | PG Diploma in AI-ML & Agentic AI Engineering**  
Day 7 PM · Take-Home Assignment

---

## What This Repo Contains

```
day7-pm-variables-datatypes/
├── finance_calculator.py     # Main script — Part A + B
├── type_conversion_matrix.py # Part D — tested type conversions
├── sample_output.txt         # Sample run output
├── requirements.txt
├── .gitignore
└── README.md                 # Part C answers + Part D evaluation
```

---

## Part A — Personal Finance Calculator

### How to Run

```bash
# Create and activate virtual environment
python -m venv finance_env
source finance_env/bin/activate      # Mac/Linux
finance_env\Scripts\activate         # Windows

# No pip install needed — uses standard library only

# Run the calculator
python finance_calculator.py
```

### What It Does

Collects 5 validated inputs and produces a formatted financial report:

| Input | Type | Validation |
|---|---|---|
| Employee name | str | Non-empty |
| Annual salary | float | > 0 |
| Tax bracket % | float | 0–50% |
| Monthly rent | float | > 0 |
| Savings goal % | float | 0–100% |

### Calculations

```
monthly_salary    = annual_salary / 12
tax_deduction     = monthly_salary × (tax_rate / 100)
post_tax_income   = monthly_salary − tax_deduction
rent_ratio        = (rent / post_tax_income) × 100
savings_amount    = post_tax_income × (savings_goal / 100)
disposable_income = post_tax_income − rent − savings_amount
```

### Code Quality

- PEP 8 snake_case throughout
- Docstrings on all functions
- Pylint score ≥ 7/10
- Black formatted

---

## Part B — Stretch Features

### 1. Indian Number Formatting

Implemented a custom `format_indian()` function — last 3 digits form the first comma group, then groups of 2, matching the Indian lakh/crore system:

```
1200000  →  ₹12,00,000.00
10000000 →  ₹1,00,00,000.00
```

### 2. Two-Employee Comparison

Run the script and select mode `2` at the prompt. Collects data for both employees separately and prints a side-by-side comparison table.

### 3. Financial Health Score (0–100)

Custom scoring formula:

| Component | Criteria | Points |
|---|---|---|
| Rent ratio | < 30% of net | 40 |
| Rent ratio | 30–40% of net | 20 |
| Savings rate | > 20% | 40 |
| Savings rate | 10–20% | 20 |
| Disposable ratio | > 20% of net | 20 |
| Disposable ratio | 10–20% of net | 10 |

Labels: 80–100 = Excellent, 60–79 = Good, 40–59 = Fair, < 40 = Needs Attention

---

## Part C — Interview Ready

### Q1: Explain the output of each line

```python
print(type(True))
# Output: <class 'bool'>
# bool is a first-class type in Python

print(isinstance(True, int))
# Output: True
# bool is a SUBCLASS of int in Python — True and False are literally 1 and 0

print(True + True + False)
# Output: 2
# Because True=1 and False=0, this is 1+1+0=2

print(int(3.99))
# Output: 3
# int() TRUNCATES toward zero — it does NOT round. int(3.99) = 3, not 4

print(bool("False"))
# Output: True
# Any non-empty string is truthy — the word "False" is still a string with characters

print(bool(""))
# Output: False
# Empty string is one of Python's falsy values

print(0.1 + 0.2 == 0.3)
# Output: False
# Floating point numbers are stored in binary — 0.1 and 0.2 cannot be represented
# exactly in binary, so 0.1+0.2 = 0.30000000000000004, not 0.3

print("5" + "3")
# Output: 53
# String concatenation, not addition — the + operator joins strings

print(5 + 3)
# Output: 8
# Integer addition
```

---

### Q2: analyze_value() Function

```python
def analyze_value(value):
    """Return a formatted string describing a value's type, truthiness, and length."""
    try:
        length = len(value)
    except TypeError:
        length = "N/A"
    return (
        f"Value: {value} | "
        f"Type: {type(value).__name__} | "
        f"Truthy: {bool(value)} | "
        f"Length: {length}"
    )

# Test cases:
# analyze_value(42)        → "Value: 42 | Type: int | Truthy: True | Length: N/A"
# analyze_value("")        → "Value:  | Type: str | Truthy: False | Length: 0"
# analyze_value([1, 2, 3]) → "Value: [1, 2, 3] | Type: list | Truthy: True | Length: 3"
# analyze_value(None)      → "Value: None | Type: NoneType | Truthy: False | Length: N/A"
# analyze_value((1,))      → "Value: (1,) | Type: tuple | Truthy: True | Length: 1"
```

Key insight: `try/except TypeError` handles the length check cleanly — `int`, `float`, `bool`, and `None` don't support `len()` and raise `TypeError`.

---

### Q3: The 4 Bugs — Found and Fixed

```python
# ORIGINAL CODE WITH BUGS
name = input("Name: ")
age = input("Age: ")           # Bug 1: age is str, input() always returns str

if age >= 18:                  # Bug 2: comparing str to int crashes (TypeError)
    status = "Adult"
else:
    status = "Minor"

print(f"name is {age} years old and is a {status}")   # Bug 3: {name} not "name"
print(f"In 5 years: {age + 5}")    # Bug 4: str + int fails (TypeError)

score = 85.5
print(f"Score: {score:.0}")    # Bug 5 (bonus): invalid f-string spec, needs {score:.0f}
```

```python
# FIXED CODE
name = input("Name: ")
age = int(input("Age: "))      # Fix 1 + 2: cast to int immediately

if age >= 18:
    status = "Adult"
else:
    status = "Minor"

print(f"{name} is {age} years old and is a {status}")  # Fix 3: use variable {name}
print(f"In 5 years: {age + 5}")    # Fix 4: now works since age is int

score = 85.5
print(f"Score: {score:.0f}")   # Fix 5: add 'f' to format spec
```

**Note:** The assignment states 4 bugs, but there are actually 5. Bug 5 (the f-string format spec `:.0` missing the `f`) is a real error that causes a `ValueError` at runtime. Finding the extra bug demonstrates deeper understanding of f-string format specifications.

---

## Part D — AI-Augmented Task

### Prompt Used

> *"Generate a Python type conversion matrix showing what happens when you convert between int, float, str, bool, list, and tuple — include edge cases and potential errors."*

### What the AI Got Right

The AI correctly covered all the standard happy-path conversions: `int(3.99)` truncating to 3, `bool("")` being False, `list("hello")` splitting into characters, and `str()` never raising errors. It also correctly flagged `int("3.14")` as a `ValueError` and noted that `list(42)` raises `TypeError` because integers are not iterable.

### What the AI Got Wrong or Missed

The AI missed several important edge cases that were discovered during manual testing. It did not mention that `bool` is a subclass of `int`, which means `isinstance(True, int)` returns `True` and `True + True` evaluates to `2`. It missed the single-element tuple trap — `(42)` is just an integer, not a tuple; you need `(42,)`. It also failed to mention that large integers converted to float lose precision (`float(10**18 + 1) == float(10**18)` returns `True`). Most critically, it did not warn that `int("  42  ")` with whitespace actually works fine, while `int("3.14")` fails and requires the two-step `int(float("3.14"))`. The floating point equality trap (`0.1 + 0.2 != 0.3`) was mentioned but not fully explained in terms of binary representation.

**Word count: ~185 words**

All conversions were verified by running `type_conversion_matrix.py`. See that file for complete tested output.

---

## Git Commit

```bash
git add .
git commit -m "Day 7: Add personal finance calculator"
git push origin main
```

# Task 1: Python Programming Assignment 01

**Topic:** Fundamentals of Python Programming

This folder contains my solutions to Assignment 01. The assignment applies
Python data types, string operations, Boolean logic, comparison operators,
conditional statements, lists and tuples to practical problems.

## Files

| File | Problem | Concepts Used |
|------|---------|---------------|
| `Q1.py` | Username Validation System | `input()`, string methods (`strip()`, `lower()`, `len()`), comparison operators, `if/elif/else` |
| `Q2.py` | Student Marks Analysis | Lists, tuples, `type()`, `max()`, `min()`, Boolean expressions, mutable vs immutable |
| `Q3.py` | Online Shopping Discount Eligibility | Type conversion, string handling, Boolean logic, conditional statements |

## Overview of Each Solution

### Q1: Username Validation
Accepts a username and checks three rules:
1. It must not contain only spaces.
2. It must have at least 5 characters.
3. It must not be "admin" (case-insensitive).

It prints "Valid" or "Invalid" along with the reason for rejection.

### Q2: Student Marks Analysis
Stores five marks in a list and converts them to a tuple. It displays both
with their data types, finds the highest and lowest marks, counts the
students who scored at least 40, and checks that all marks are within
0 to 100. It also shows that a list can be changed but a tuple cannot.

### Q3: Shopping Discount Eligibility
Takes the order amount and membership status, validates the amount
(0 to 1,00,000), and applies the discount rules:
- Order of Rs.5,000 or more: 15% discount
- Member with Rs.2,000 to below Rs.5,000: 10% discount
- Otherwise: no discount

It displays the original amount, discount amount, final payable amount and
eligibility status.

## How to Run

Make sure Python 3 is installed, then run:

```bash
python Q1.py
python Q2.py
python Q3.py
```

## Test Cases

- **Q1:** `Anjali123`, `abc`, `"   "` (spaces), `ADMIN`
- **Q2:** `[78, 35, 92, 40, 61]`
- **Q3:** (6000, no), (3000, yes), (1500, no), (100001, yes)

## Note

Only concepts taught in class are used. No loops or functions are used in Q2.

---

**Author:** Charith

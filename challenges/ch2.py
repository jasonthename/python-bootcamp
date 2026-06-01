"""
Challenge 2: Student Status Report

Main idea:
Use comparison operators, if / elif / else, for loops, range(), and while loops
from code_examples.py.

Teaching goal:
This challenge still asks you to type many straightforward lines, but now your
program will make decisions. You are practicing the shape of control flow:
"if this is true, do this; otherwise, do something else."

Scenario:
You are writing a simple status report for one college student. The program
will check grades, attendance, account balance, and a small set of quiz scores.

Rules:
- Use variables, print(), f-strings, if / elif / else, for loops, and while loops.
- Use comparison operators such as ==, !=, >, <, >=, and <=.
- Use at least one for loop with range().
- Use at least one for loop that looks at several hard-coded scores.
- Use one while loop that counts upward.
- Do not use functions or classes yet.

Steps:
1. Create variables for:
   - student_name
   - course_name
   - current_score
   - attendance_percent
   - account_balance
   - credits_taken
2. Print a heading for the report.
3. Use if / elif / else to print a letter grade:
   - 90 or higher: A
   - 80 to 89: B
   - 70 to 79: C
   - 60 to 69: D
   - below 60: F
4. Use another if / else to print whether attendance is acceptable.
   Choose your own cutoff, such as 75 percent.
5. Use another if / else to print whether the student has a balance due.
6. Use if / elif / else to describe the credit load:
   - 12 or more credits: full time
   - 6 to 11 credits: part time
   - fewer than 6 credits: light schedule
7. Create a small list of five quiz scores.
8. Use a for loop to print each quiz score.
9. Inside that same loop, print whether each quiz score is passing or needs work.
10. Use a for loop with range() to print week numbers from 1 through 5.
11. Use a while loop to count study sessions from 0 through 5.

Example output idea:
Status Report: English 101
Student: Maya Johnson
Current score: 84
Letter grade: B
Attendance is acceptable.
Balance due: $125.50
Credit load: full time
Quiz score 78 is passing.
Quiz score 55 needs work.
Week 1 check-in complete.
Study session count: 0

Check your work:
- Your indentation is consistent.
- Every if statement has a clear condition.
- Your loops do not run forever.
- You can explain why each printed message appears.

Stretch, if you finish early:
- Add a second student by creating a second set of variables.
- Add an even / odd check for the week numbers.
- Print a final message only if the grade and attendance are both acceptable.
"""

# Write your code below this line.

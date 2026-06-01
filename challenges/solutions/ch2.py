student_name = "Maya Johnson"
course_name = "English 101"
current_score = 84

attendance_percent = 0.60
account_balance = 125.50
credits_taken = 15
quiz_scores = [78, 55, 92, 88, 67]

print("Status Report:", course_name)
print(f"Student: {student_name}")
print(f"Current Score: {current_score}")

if current_score >= 90:
    print("Letter grade: A")
elif current_score >= 80:
    print("Letter grade: B")
elif current_score >= 70:
    print("Letter grade: C")
elif current_score >= 60:
    print("Letter grade: D")
else:
    print("Letter grade: F")

if attendance_percent >= 0.75:
    print("Attendance is acceptable.")
else:
    print("Attendance is not acceptable.")

if account_balance > 0:
    print(f"Balance due: ${account_balance}")
else:
    print("No balance due.")

if credits_taken >= 12:
    print("Credit load: full time")
elif credits_taken >= 6:
    print("Credit load: part time")
else:
    print("Credit load: light schedule")

for score in quiz_scores:
    if score >= 60:
        print(f"Quiz score {score} is passing.")
    else:
        print(f"Quiz score {score} needs work.")

for week in range(1, 6):
    print(f"Week {week} check-in complete.")

study_session_count = 0
while study_session_count <= 5:
    print(f"Study session count: {study_session_count}")
    study_session_count += 1
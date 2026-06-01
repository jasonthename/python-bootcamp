import math

print("===============================")
print("*** Study Helper ***")
print("===============================")

def greet_student(name):
    return f"Hello, {name}!"

def add_points(score, extra_credit):
    return score + extra_credit

def score_to_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    
def circle_area(radius):
    return math.pi * radius ** 2

# Greet students
print(greet_student("Maya"))
print(greet_student("Liam"))

# Scores and grades
scores = [78, 91, 85, 67, 59]
extra_credit = 5

for score in scores:
    updated_score = add_points(score, extra_credit)
    grade = score_to_grade(updated_score)
    print(f"Original score: {score} | Updated score: {updated_score} | Grade: {grade}")

# Circle area
radius = 5
print(f"Circle area: {circle_area(radius)}")

radii = [2, 4, 6, 8]
area_results = {}

for r in radii:
    area_results[r] = circle_area(r)

print(f"Circle areas: {area_results}")
print(f"The area of a circle with radius {radii[1]} is about {area_results[radii[1]]:.2f}.")
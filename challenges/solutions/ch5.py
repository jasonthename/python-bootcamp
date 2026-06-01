class Student:
    def __init__(self, name, age, course, score):
        self.name = name
        self.age = age
        self.course = course
        self.score = score

    def introduce(self):
        return f"Hello, my name is {self.name} and I am taking {self.course}."

    def grade(self):
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        elif self.score >= 70:
            return "C"
        elif self.score >= 60:
            return "D"
        else:
            return "F"

    def add_extra_credit(self, points):
        self.score += points
        if self.score > 100:
            self.score = 100

    def report(self):
        letter_grade = self.grade()
        return f"{self.name} is taking {self.course} with a score of {self.score} and a letter grade of {letter_grade}."

if __name__ == "__main__":
    print("Course Tracker")
    student1 = Student("Maya", 20, "Python 101", 94)
    student2 = Student("Luis", 22, "English 101", 78)
    student3 = Student("Ava", 19, "Math 101", 88)

    students = [student1, student2, student3]

    for student in students:
        print(student.introduce())

    student1.add_extra_credit(5)

    for student in students:
        print(student.report())

    student2.score = 82
    print(student2.report())
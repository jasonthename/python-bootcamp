"""
Challenge 5: Course Tracker Class

Main idea:
Use object-oriented programming from code_examples.py. You will create a class,
store data on objects, write methods, and use if __name__ == "__main__": to
organize the program.

Teaching goal:
This challenge asks for more elevated thinking and less repeated typing. Instead
of writing separate variables and print statements for every student, you will
build a reusable Student class and create several Student objects from it.

Scenario:
You are writing a tiny course tracker for an instructor. Each student has a
name, age, course, and score. The class should know how to introduce the student,
update the score, and report the student's grade.

Rules:
- Create one class named Student.
- Use __init__() to set object attributes.
- Create at least three methods besides __init__().
- Instantiate at least three Student objects.
- Store the Student objects in a list.
- Loop through the list and call methods on each object.
- Use if __name__ == "__main__": near the bottom of the file.

Class requirements:
1. Student.__init__(self, name, age, course, score)
   - Save all four values as attributes.

2. introduce(self)
   - Return a sentence such as:
     "Hello, my name is Maya and I am taking Python 101."

3. grade(self)
   - Return a letter grade using the same scale from Challenge 2.

4. add_extra_credit(self, points)
   - Add points to the student's score.
   - Keep the score from going above 100 if you want an extra challenge.

5. report(self)
   - Return one complete summary sentence with the student's name, course,
     numeric score, and letter grade.

Program steps:
1. Define the Student class.
2. Under if __name__ == "__main__":, print a heading.
3. Create at least three Student objects.
4. Put the objects into a list named students.
5. Loop through students and print each introduction.
6. Add extra credit to at least one student.
7. Loop through students again and print each report.
8. Change one student's score directly, then print that student's updated report.

Example output idea:
Course Tracker
Hello, my name is Maya and I am taking Python 101.
Hello, my name is Luis and I am taking English 101.
Maya has a 94 in Python 101, which is an A.
Luis has a 78 in English 101, which is a C.

Check your work:
- You use self when reading or changing object attributes inside the class.
- Methods are indented inside the class.
- Main program code is indented under if __name__ == "__main__":.
- You create objects once, then reuse them by calling methods.
- Your class removes repetition compared with writing separate code for each student.

Stretch, if you finish early:
- Add an is_passing() method that returns True or False.
- Add a birthday() method that increases age by 1.
- Add a dictionary that counts how many students are in each course.
- Print a final course summary after the object reports.
"""

# Write your code below this line.

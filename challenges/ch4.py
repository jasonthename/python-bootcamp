"""
Challenge 4: Study Helper Functions

Main idea:
Use functions, return values, the math module, loops, and dictionaries from
code_examples.py to reduce repeated code.

Teaching goal:
The first three challenges made you type many direct statements. Now you should
start typing less repeated code by putting reusable work inside functions.
The concept level goes up, but the total amount of repeated code should go down.

Scenario:
You are creating a small study helper program. It can greet students, add points,
convert scores to letter grades, calculate circle areas for a geometry review,
and store results.

Rules:
- Import math.
- Define at least four functions.
- Each function should have a clear job.
- At least three functions must return a value.
- Use a loop to call one of your functions multiple times.
- Use a dictionary to store calculated results.
- Do not use classes yet; that comes next.

Required functions:
1. greet_student(name)
   - Takes a student's name.
   - Returns a greeting string.

2. add_points(score, extra_credit)
   - Takes a score and extra credit amount.
   - Returns the new score.

3. score_to_grade(score)
   - Takes a numeric score.
   - Returns "A", "B", "C", "D", or "F".

4. circle_area(radius)
   - Takes a radius.
   - Uses math.pi.
   - Returns the area of the circle.

Program steps:
1. Print a heading for the study helper.
2. Call greet_student() for at least two names and print the results.
3. Create a list of at least five scores.
4. Loop through the scores.
5. For each score:
   - Add extra credit with add_points().
   - Convert the updated score with score_to_grade().
   - Print a formatted summary line.
6. Create a list of at least four circle radii.
7. Create an empty dictionary named area_results.
8. Loop through the radii.
9. Store each radius as a dictionary key and each area as its value.
10. Print the dictionary.
11. Print one polished summary sentence using an f-string.

Example output idea:
Welcome to the Study Helper
Hello, Maya!
Original score: 78 | Updated score: 83 | Grade: B
Original score: 91 | Updated score: 96 | Grade: A
Circle areas: {2: 12.566370614359172, 4: 50.26548245743669}
The area of a circle with radius 4 is about 50.27.

Check your work:
- Your functions are defined before you call them.
- Your return statements send values back to the main program.
- You are not copying the same grade logic many times.
- Your area function uses math.pi instead of typing 3.14 directly.

Stretch, if you finish early:
- Add a function that calculates the average of several scores.
- Round circle areas to two decimal places when printing.
- Add comments above each function explaining its purpose.
"""

# Write your code below this line.

'''
create a program that manages a student's marks 
and calculates their academic performance.

Requirements:
1. Create a function to take the student name.
2. Ask the student to enter marks for 5 subjects.
3. Create a function to calculate total marks.
4. Create another function to calculate the percentage.
5. Create a function to determine the grade using conditions.
6. Display the student name, total marks, percentage, and grade.
7. Use a separate function to display the final result.

Grading criteria:
Percentage	Grade
90– 100	A+
80– 89	A
70– 79	B
60– 69	C
50– 59	D
Below 50	Fail

Concepts: Functions, parameters, arguments, return, conditions, built-in functions.

'''

print("\n----Student Grade Management System----\n")
# 1. Create a function to take the student name.
# 2. Ask the student to enter marks for 5 subjects.


def student_info():

    name = input("enter student name:")
    mark = [0] * 6  # Initialize a list
    for i in range(1, 6):
        mark[i] = int(input(f"enter marks for subject {i}: "))

    return name, mark[1:6]


# 3. Create a function to calculate total marks.
# 4. Create another function to calculate the percentage.


def calculating_total_marks(marks):
    total_marks = sum(marks)  # (why marks[1:6] not used )
    return total_marks


def calculating_percentage(total_marks):
    perc = (total_marks / 500) * 100
    return perc

# 5. Create a function to determine the grade using conditions.


def grades(perc):
    if perc >= 90:
        return "A+"
    elif perc >= 80:
        return "A"
    elif perc >= 70:
        return "B"
    elif perc >= 60:
        return "C"
    elif perc >= 50:
        return "D"
    else:
        return "Fail"

# 6. Display the student's name, total marks, percentage, and grade.
# 7. Use a separate function to display the final result.


def result(name, total_marks, perc, grade):
    print(f"Student Name: {name}")
    print(f"Total Marks: {total_marks}")
    print(f"Percentage: {perc}%")
    print(f"Grade: {grade}")


name, mark = student_info()     # why name, mark = student_info()
total_marks = calculating_total_marks(mark)
percentage = calculating_percentage(total_marks)
grade = grades(percentage)
result(name, total_marks, percentage, grade)

print("\n----End of Student Grade Management System----\n")

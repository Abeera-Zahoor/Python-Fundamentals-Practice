"""
if-else statement : 
- What if the condition is False?
- This is where else comes in.

age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

    
Example output 1:
Enter your age: 22
You are an adult.

Example output 2:
Enter your age: 15
You are a minor.    
"""

'''
another shorter way to write an if-else statement is to use a ternary operator.

1. Normal if-else statement
age = 20
if age >= 18:    
    print("You are an adult")
else:    
    print("You are a minor")


2. Ternary operator (shorter way)
    - syntax
    - value_if_true if condition else value_if_false

age = 20
message = "You are an adult" if age >= 18 else "You are a minor"

print(message)


Output:
You are an adult

'''

marks = int(input("Enter your marks: "))
grade = "Pass" if marks >= 50 else "Fail"
print(grade)

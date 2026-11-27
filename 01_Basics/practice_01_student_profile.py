'''
program for showing profile that uses the concept of 

input and output 
variables
type_casting
f_string
'''

print("========== STUDENT PROFILE ==========\n")
student_name = input("please Enter your full name?")
print("WELCOME! " + student_name + " in the profile showing mini program")

age = int(input("would you tell me about your age?"))
print("after  5 years your age gonna be " + str(age + 5))

degree = input("what is your education level right now? ")
print(
    f"oh wow amazing that you have done {degree} at the age of {age} good {student_name}")

print("\n========== END OF STUDENT PROFILE ==========")

'''
Input: Taking information from the user i.e
example 1
name = input("Enter your name: ")
print("Welcome", name)

Output:
Enter your name: Abeera
Welcome Abeera

example 2
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

print("Full Name:", first_name, last_name)

Output:
Enter your first name: Abeera
Enter your last name: Zahoor
Full Name: Abeera Zahoor

____

Output: Displaying information to the user i.e 

first_name = "Abeera"
last_name = "Zahoor"
age = 22

print(first_name)
print(age)
print(first_name, last_name)

Output:
Abeera
22
Abeera Zahoor

'''

'''
Input always returns a string
For example:
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
print(num1 + num2)

Output:
1020

Type casting with input : 
To perform mathematical calculations we convert the input into a number by using the data_type conversion functions i.e int(), float() etc

for example:
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1 + num2

print("Sum:", result)

Output:
Enter first number: 10
Enter second number: 20
Sum: 30

example 2
price = float(input("Enter product price: "))

print("Price:", price)

output:
Enter product price: 19.99
Price: 19.99
'''

'''
Formatted output f-strings: 
F-strings make displaying variables easier.

name = "Abeera"
age = 22

print(f"My name is {name} and I am {age} years old.")

output:
My name is Abeera and I am 22 years old.
'''

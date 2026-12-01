'''
Loops : 
- they are used to repeat a block of code multiple times 
- without writing the same code again and again.

For loop : is used when you want to repeat something 
for a specific number of times or iterate through a sequence (such as a list or string).

Syntax:
for variable in sequence:    

Example 1: Print numbers from 1 to 5
for number in range(1, 6):
    print(number)

Output:
1
2
3
4
5

'''

'''
The range() function generates a sequence of numbers.
Syntax	Meaning
range(5)	Numbers 0 to 4
range(1, 6)	Numbers 1 to 5
range(2, 11)	Numbers 2 to 10
range(1, 10, 2)	Numbers 1, 3, 5, 7, 9

Important: The ending number is excluded from the range.
'''

'''
Example : Multiplication table
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


Output:
If the user enters 5:
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
...
5 x 10 = 50


Example : Sum of numbers
total = 0
for i in range(1, 6):
    total = total + i
print("Total:", total)


Output:
Total: 15

'''

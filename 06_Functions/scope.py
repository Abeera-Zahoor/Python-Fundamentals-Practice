'''
Scope : 
    - means where a variable can be accessed in your program.

There are two important types.

A. Local Scope
    - A variable created inside a function is called a local variable.
    - It is normally accessible only inside that function.
    - in example, 'name' belongs to the 'student()' function.

def student():
        name = "Abeera"    
        print(name)     # print(name) only would cause a NameError

student()


B. Global Scope
    - A variable created outside a function is called a global variable.
    - It can be accessed inside functions.

name = "Abeera"

def student():
    print("Student name:", name)

student()
print(name)

Output:
Student name: Abeera
Abeera


C. The global keyword
    - If you want to modify a global variable from inside a function, you can use global.
    - Without global, assigning to balance inside the function 
      would create a local variable instead.

balance = 50000

def withdraw():
    global balance
    balance -= 5000
    print("Remaining balance:", balance)

withdraw()

Output:
Remaining balance: 45000



'''

'''

Parameters :
    - variables written inside the parentheses when defining a function.
    - they are used to pass information into a function.
    - student_info(name, age):  name and age are parameters

Arguments :
    - the actual values you provide when calling that function
    - they are the values passed to the parameters when the function is called
    - student_info("John", 20): "John" and 20 are arguments

Example:
def student_info(name, age):  
   print("Student name:", name)   
    print("Student age:", age)
    
student_info("Abeera", 22)  

Output:
Student name: Abeera
Student age: 22
'''


'''
Types of arguments

1. Positional arguments
    - Values are assigned according to their position.
    - like in the example, "Abeera" is assigned to name 
    - 21 is assigned to age based on their position.

    def introduce(name, age):   
        print(name, age)
    
    introduce("Abeera", 21)


2. Keyword arguments
    - You specify the parameter name when passing the value.
    - This allows to pass the arguments in any order.
    - example shows that the order doesn't matter when using keyword arguments.


    def introduce(name, age):
        print(name, age)
    
    introduce(age=22, name="Abeera")


3. Default arguments
    - You can assign a default value to a parameter.
    - If the caller doesn't provide a value for that parameter,
    than the default value will be used.

def welcome(name="Guest"):    
    print("Welcome", name)
    
welcome("Abeera")    
welcome()

Output:
Welcome Abeera
Welcome Guest


4. Variable-length arguments (*args)
    - Use *args when you want a function to accept any number of positional arguments
    - 


def add_numbers(*numbers):
    total = 0    
    for number in numbers:
        total += number  
        print("Total:", total)
        
add_numbers(10, 20, 30)
add_numbers(5, 10, 15, 20, 25)


Output:
Total: 60
Total: 75

'''

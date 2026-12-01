'''
A tuple is a collection of elements that cannot be modified after creation.

Tuples are:
    - Ordered
    - Immutable
    - Allow duplicate values
    - Can contain different data types

Creating a tuple
    colors = ("Red", "Blue", "Green", "Yellow")
    print(colors)    # ('Red', 'Blue', 'Green', 'Yellow')

Accessing elements
    colors = ("Red", "Blue", "Green")
    
    print(colors[0])    # Red
    print(colors[-1])   # Green

'''

'''
Why are tuples immutable?
    Once a tuple is created, you cannot directly add, remove, or change its elements.
    
    numbers = (10, 20, 30)
    numbers[0] = 100  # TypeError

'''

'''
Important tuple methods

    Method	Purpose
        count()	Counts occurrences
        index()	Returns the index of the first occurrence

Tuples have fewer built-in methods than lists because they cannot be modified.

'''

'''

Single-element tuple This is a common interview question.
    a = (10)
    b = (10,)

    print(type(a))  # int
    print(type(b))  # tuple

The comma makes it a tuple.

'''

'''

Tuple unpacking

student = ("Abeera", 22, "BSIT")
name, age, degree = student

print(name)    # Abeera
print(age)     # 22
print(degree)  # BSIT

'''

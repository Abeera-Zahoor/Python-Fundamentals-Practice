'''
A list is a collection of elements stored in a single variable.

Lists are:
    - Ordered : Maintains the order in which elements are stored.
    - Mutable : Can be changed after creation.
    - Allow duplicate values
    - Can contain different data types

Creating a list

    fruits = ["Apple", "Banana", "Mango", "Orange"]
    numbers = [10, 20, 30, 40, 50]
    mixed = ["Abeera", 22, True, 3.5]

    print(fruits)
    print(numbers)
    print(mixed)

'''

'''

Accessing list elements (Indexing)
    Python indexing starts from 0.

    fruits = ["Apple", "Banana", "Mango", "Orange"]
    print(fruits[0])  # Apple
    print(fruits[1])  # Banana
    print(fruits[-1]) # Orange
    print(fruits[-2]) # Mango

'''

'''

List slicing
    Slicing allows us to access a specific portion of a list.

    Syntax:
    list[start:end:step]

    Example:

    numbers = [10, 20, 30, 40, 50]
    print(numbers[1:4])  # [20, 30, 40]
    print(numbers[:3])   # [10, 20, 30]
    print(numbers[2:])   # [30, 40, 50]
    print(numbers[::-1]) # [50, 40, 30, 20, 10]

'''

'''

Important list methods

        Method	                            Purpose

        append()	                        Adds one element at the end
        extend()	                        Adds multiple elements
        insert()	                        Adds an element at a specific index
        remove()	                        Removes a specified value
        pop()	                            Removes and returns an element
        clear()	                            Removes all elements
        sort()	                            Sorts the list
        reverse()	                        Reverses the list
        index()	                            Returns the index of an element
        count()	                            Counts occurrences of an element
        copy()	                            Creates a shallow copy

Example:

numbers = [10, 20, 30]

numbers.append(40)
print(numbers) # [10, 20, 30, 40]

numbers.insert(1, 15)
print(numbers) # [10, 15, 20, 30, 40]

numbers.remove(20)
print(numbers) # [10, 15, 30, 40]

numbers.pop()
print(numbers) # [10, 15, 30]

numbers.sort()
print(numbers) # [10, 15, 30]


List comprehension

    List comprehension provides a shorter way to create lists.

    Normal approach:
        squares = []
        for number in range(1, 6):    
            squares.append(number ** 2)

        print(squares) # [1, 4, 9, 16, 25]

    Using list comprehension:
        squares = [number ** 2 for number in range(1, 6)]
        print(squares) # [1, 4, 9, 16, 25]

'''

'''

Iterable: Something you can loop through.
Iterator: Something that gives you one element at a time and remembers where it has reached.

'''

'''
An iterable is an object that contains elements that we can access one by one.

Examples of iterables in Python:

    - Lists
    - Tuples
    - Strings
    - Dictionaries
    - Sets
    - Range objects

Example:

fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)

Output:
    Apple
    Banana
    Mango
'''

'''

An iterator is an object that returns elements one at a time.

Unlike an iterable, an iterator remembers its current position.

Python provides two important built-in functions:

    - iter()     –   Converts an iterable into an iterator.
    - next()     –   Retrieves the next element from an iterator.

Example:

numbers = [10, 20, 30, 40]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))


Output:
    10
    20
    30
    40
'''

'''
Iterable	                            Iterator

Can be looped over	                    Produces elements one at a time
Can provide an iterator	                Keeps track of its position
Uses iter() to get an iterator	        Uses next() to get the next value
Examples: list, tuple, string	        Examples: list iterator, generator
Usually reusable	                    Usually consumed as you iterate

'''

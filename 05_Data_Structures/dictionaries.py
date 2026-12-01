'''
Dictionary
 - stores key-value pairs. You use the key to find the value, like looking up a word in a real dictionary.

Key rules

    - Keys must be unique and immutable (if you change the value of a key, 
        it will remove the old value and add the new one).
    - Values can be anything and can repeat.
    - Dictionaries keep insertion order.

Creating a dictionary
    student = {
        "name": "Abeera",
        "age": 21,
        "degree": "BSIT"
    }

    print(student)    # {'name': 'Abeera', 'age': 21, 'degree': 'BSIT'}

Accessing values
    print(student["name"])    # Abeera
    print(student.get("age")) # 21

you can also use the get() method to access values. 
If the key doesn't exist, it will return None instead of raising an error.

adding and updating values
    student["age"] = 22    # update age
    student["email"] = "abeera@example.com"  # add new key-value pair   
    print(student)    # {'name': 'Abeera', 'age': 22, 'degree': 'BSIT', 'email': 'abeera@example.com'}

Removing values
    del student["degree"]    # remove key-value pair    
    print(student)    # {'name': 'Abeera', 'age': 22, 'email': 'abeera@example.com'}    

important dictionary methods

        Method	                        Purpose
        keys()	                    Returns a view of all keys
        values()	                Returns a view of all values
        items()	                    Returns a view of all key-value pairs
        pop()	                    Removes a specified key and returns its value
        popitem()	                Removes the last inserted key-value pair
        clear()	                    Removes all items from the dictionary
        copy()	                    Returns a shallow copy of the dictionary

looping through a dictionary
    student = {
        "name": "Abeera",
        "age": 22,
        "degree": "BSIT"
    }

    for key in student:
        print(key, ":", student[key])
    
    output:
    name : Abeera
    age : 22
    degree : BSIT
'''

'''

operators are special symbols or keywords used to perform operations on variables and values.

For example:
    a = 10
    b = 5
    print(a + b)

Output:
15


Python has 7 main categories of operators:

1. Arithmetic Operators
2. Comparison (Relational) Operators
3. Assignment Operators
4. Logical Operators
5. Identity Operators
6. Membership Operators
7. Bitwise Operators


1. Arithmetic operators
        Operator	                Meaning	                Example	            Result
        +	                        Addition	            7 + 2	                9
        -	                        Subtraction	            7 - 2	                5
        *	                        Multiplication	        7 * 2	                14
        /	                        Division (float)	    7 / 2	                3.5
        //	                        Floor division	        7 // 2	                3
        %	                        Modulus (remainder)	    7 % 2	                1
        **	                        Power	                7 ** 2	                49


2. Comparison operators

    They return True or False.

    5 == 5     # equal: True
    5 != 3     # not equal: True
    5 > 3      # True
    5 <= 3     # False

3. Logical operators

    TO COMBINE CONDITIONAL STATEMENTS
    
    age = 20
    print(age > 18 and age < 30)    # True (both must be true)
    print(age < 18 or age > 19)     # True (at least one true)
    print(not age > 18)             # False (reverses result)


4. Assignment operators
        TO ASSIGN a value to a variable, 
        OR to modify the value of a variable

        x = 10
        x += 5      # x = x + 5  -> 15
        x -= 3      # 12
        x *= 2      # 24
        x //= 5     # 4

5. Membership operators
        TO CHECK if a value is present in a sequence (like a list, tuple, or string)

        print("a" in "apple")            # True
        print(3 not in [1, 2, 3])        # False

6. Identity operators

        TO CHECK if two variables refer to the same object in memory

        a = [1, 2]
        b = [1, 2]
        c = a
        print(a == b)    # True (same values)
        print(a is b)    # False (different objects)
        print(a is c)    # True (same object)

7. Bitwise operators (less common)

        TO PERFORM BITWISE OPERATIONS ON INTEGERS

        print(5 & 3)     # AND -> 1
        print(5 | 3)     # OR  -> 7
        print(5 ^ 3)     # XOR -> 6
        print(5 << 1)    # left shift -> 10

'''

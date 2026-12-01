'''
Strings
    - is an ordered sequence of characters. Strings are immutable, so you cannot change a character in place.

Creating
    s1 = 'hello'
    s2 = "world"
    s3 = """This is a
    multi-line string"""

Indexing and slicing

s = "python"

    print(s[0])        # p
    print(s[-1])       # n (last character)
    print(s[1:4])      # yth
    print(s[:3])       # pyt
    print(s[::2])      # pto (every 2nd character)
    print(s[::-1])     # nohtyp (reversed)
    # s[0] = "P"       # error, strings are immutable

Common methods

s = "  Hello World  "

    print(s.upper())                                     # "  HELLO WORLD  "
    print(s.lower())                                     # "  hello world  "
    print(s.strip())                                     # "Hello World" (removes outer spaces)
    print(s.replace("World", "Python"))                  # "  Hello Python  "
    print(s.strip().split())                             # ['Hello', 'World']
    print("-".join(["a", "b", "c"]))                     # a-b-c
    print("hello".capitalize())                          # Hello
    print("hello".title())                               # Hello


Searching and checking


text = "learning python is fun"

    print(text.find("python"))        # 9 (index, or -1 if not found)
    print(text.count("n"))            # 4
    print(text.startswith("learn"))   # True
    print(text.endswith("fun"))       # True
    print("123".isdigit())            # True
    print("abc".isalpha())            # True

String formatting

name = "Ali"
age = 22

print(f"My name is {name} and I am {age}")       # f-string (best)

print("My name is {} and I am {}".format(name, age))

print(f"Pi is {3.14159:.2f}")                    # Pi is 3.14 
# The .2f formats the number to 2 decimal places.

'''

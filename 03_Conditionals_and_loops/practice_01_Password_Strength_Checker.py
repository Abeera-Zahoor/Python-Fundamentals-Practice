'''
----Password Strength Checker----

Task: Ask the user to enter a password.

Check the following:
    - At least 8 characters.
    - Contains at least one digit.
    - Contains at least one uppercase letter.
Display:
    - Strong password
    - Weak password

'''

print("----Password Strength Checker----")
password = input("Enter a password: ")
while not (len(password) >= 8 and
           any(char.isdigit() for char in password) and
           any(char.isupper() for char in password)):
    print("Weak password make shure it has at least 8 characters, "
          "contains at least one digit, and contains at least one uppercase letter.")
    password = input("Enter a password: ")
else:
    print("Strong password")

print("----End of Password Strength Checker----")

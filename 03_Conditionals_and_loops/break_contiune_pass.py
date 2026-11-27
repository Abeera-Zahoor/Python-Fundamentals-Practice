'''
break : immediately stops the loop, even if the loop condition is still true.
Example 1:
for i in range(1, 6):
   if i == 3:
   break
   print(i)

Output:
1
2

Example 2:
correct_password = "python123"

while True:
    password = input("Enter password: ")

    if password == correct_password:
        print("Login successful!")
        break

    print("Incorrect password!")

output:
Enter password: abc
Enter password: python123
Login successful!
'''

'''

continue : skips the current iteration and moves to the next iteration of the loop.
Example 1:
for i in range(1, 6):
   if i == 3:
   continue
   print(i)
Output:
1
2
4
5

Example 2:
for i in range(1, 11):

    if i % 2 == 0:
        continue

    print(i)
Output:
1
3
5
7
9
'''


'''
pass : does nothing and is used as a placeholder in situations 
where code is syntactically required but you don't want to execute any code.
(Does nothing; acts as a placeholder)

Example 1:
for i in range(1, 6): 
   if i == 3:      
   pass  
   print(i)
Output:
1
2
3
4

Example 2:
password = input("Enter password: ")

if len(password) < 8:
    pass  # I will add validation later
else:
    print("Password accepted!")

Output:
Enter password: abc 
Password accepted!

'''

'''
visual understanding:

break
Loop → 1 → 2 → STOP

continue
Loop → 1 → 2 → Skip 3 → 4 → 5

pass
Loop → 1 → 2 → 3 → 4 → 5 (no action)

'''

'''
return statement :
    - sends a result from a function back to the place where it was called.


Using print()
def add(a, b):
    print(a + b)

result = add(10, 20)
print(result)

Output:
30


Now you can reuse the returned value:
def add(a, b):
    return a + b
    
answer = add(10, 20)
print(answer + 50)
print(answer * 2)

Output:
80
60

'''

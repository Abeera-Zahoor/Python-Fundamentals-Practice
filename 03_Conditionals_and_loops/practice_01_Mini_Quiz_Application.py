'''
Task: Create a quiz with 5 questions.

Requirements:
- Display one question at a time.
- Ask the user to enter an answer.
- Check whether the answer is correct.
- Add 1 point for every correct answer.
- Display the final score.
- Display a message based on the score.

using for loop, if_else statements, nested if-else, or, and f-strings.

'''

score = 0

for i in range(1, 6):

    if i == 1:
        answer = input("1. What is the capital of Pakistan? ")
        if answer == "Islamabad" or answer == "islamabad":
            print("Good job!\n")
            score += 1
        else:
            print("this is a wrong answer \n")

    elif i == 2:
        answer = input("2. How many continents are there in the world? ")
        if answer == "7" or answer == "seven":
            print("Amazing!\n")
            score += 1
        else:
            print("this is a wrong answer \n")

    elif i == 3:
        answer = input("3. What is the largest ocean in the world? ")
        if answer == "Pacific Ocean" or answer == "pacific ocean":
            print("Great! \n")
            score += 1
        else:
            print("this is a wrong answer \n")

    elif i == 4:
        answer = input("4. How many days are in a week? ")
        if answer == "7" or answer == "seven":
            print("Excellent!\n")
            score += 1
        else:
            print("this is a wrong answer \n")

    elif i == 5:
        answer = input("5. Which programming language are you learning? ")
        if answer == "Python" or answer == "python":
            print("Outstanding! \n")
            score += 1
        else:
            print("this is a wrong answer \n")

print(f"Your final score is: {score}/5")

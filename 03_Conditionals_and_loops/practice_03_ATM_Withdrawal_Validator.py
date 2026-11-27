'''
Objective: Create a program that allows a user to withdraw money from an ATM while checking whether the withdrawal is valid.
Requirements
1. Set an initial account balance of Rs. 50,000.
2. Ask the user how much money they want to withdraw.
3. Check the following conditions:
   - If the withdrawal amount is less than or equal to zero, display an invalid amount message.
   - If the withdrawal amount is greater than the account balance, display insufficient balance.
   - If the withdrawal amount is not a multiple of 500, display an invalid denomination message.
   - Otherwise, approve the withdrawal.
4. Deduct the withdrawn amount from the balance.
5. Display the remaining balance.
6. Ask the user if they want to make another withdrawal.
7. Continue until the user chooses to exit.
'''

account_balance = 50000
while True:
    amount = int(input("how much money they want to withdraw?: "))
    if amount <= 0:
        print("Invalid amount. Please enter a positive amount.\n")
    elif amount > account_balance:
        print("Insufficient balance. Please enter a smaller amount.\n")
    elif amount % 500 != 0:
        print("Invalid denomination. Please enter an amount that is a multiple of 500.\n")
    else:
        print("Withdrawal approved.\n")
        account_balance -= amount
        print("Remaining balance:", account_balance)
        answer = input("Do you want to make another withdrawal? (yes/no):\n ")
        if answer.lower() != "yes":
            break

print("Thank you for using the ATM. Goodbye!")

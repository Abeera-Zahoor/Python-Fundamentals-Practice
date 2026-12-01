'''
Rebuild your previous ATM program, but this time use multiple functions.

Requirements:
- Initial balance: Rs. 50,000.
- Create a function to display the ATM menu.
- Create a function to deposit money.
- Create a function to withdraw money.
- Create a function to check the account balance.
- Use a while loop to keep the ATM running.
- Allow the user to exit the program.
Menu example:
======= ATM SYSTEM =======

1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit

Enter your choice:


Additional conditions:
- Deposits must be greater than zero.
- Withdrawals must be positive.
- Withdrawal must not exceed the balance.
- Withdrawal must be a multiple of 500.
- Update the balance after successful transactions.

Concepts: Multiple functions, parameters, return, global/local scope, loops, conditions.
'''
# Initial balance: Rs. 50,000.

balance = 50000  # global variable

# Create a function to display the ATM menu.


def Atm_menu():
    print("\n ======= ATM SYSTEM =======\n")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))
    return choice

# Create a function to deposit money.


def deposit_money():
    amount_to_add = int(input("\nEnter the amount to deposit: "))
    if amount_to_add <= 0:
        print("Invalid deposit amount. Please enter a positive amount.")
        return
    else:
        global balance  # why why whyyyy
        balance += amount_to_add
        print(f"Deposited: {amount_to_add}. New balance: {balance}")

# Create a function to withdraw money.
# Additional conditions:
# - Deposits must be greater than zero.
# - Withdrawals must be positive.
# - Withdrawal must not exceed the balance.
# - Withdrawal must be a multiple of 500.
# - Update the balance after successful transactions.


def withdraw_money():
    global balance  # why again declare global here, if already declared in deposit_money() function
    amount_to_withdraw = int(input("\nEnter the amount to withdraw:"))
    if amount_to_withdraw <= 0:
        print("Invalid withdrawal amount. Please enter a positive amount.")
        return
    elif amount_to_withdraw > balance:
        print("Insufficient balance. Please enter a smaller amount.")
        return
    elif amount_to_withdraw % 500 != 0:
        print("Invalid denomination. Please enter an amount that is a multiple of 500.")
        return
    else:
        balance -= amount_to_withdraw
        print(f"Withdrawal approved. New balance: {balance}")

# Create a function to check the account balance.


def check_balance():
    print(f"\nYour current balance is: {balance}")


while (True):
    choice = Atm_menu()

    if choice == 1:
        check_balance()
    elif choice == 2:
        deposit_money()
    elif choice == 3:
        withdraw_money()
    elif choice == 4:
        print("\nThank you for using the ATM. Goodbye!\n")
        break
    else:
        print("Invalid choice. Please try again.")

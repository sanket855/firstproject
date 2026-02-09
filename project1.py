# SMART ATM SYSYTEM----->

display_balance = 5000
login_pin = "003"

pin = input("Enter your 3 digit pin: ")

if pin == login_pin:
    print(f"Your bank balance is: {display_balance}")

    deposit = int(input("Enter your deposit amount: "))
    withdraw = int(input("Enter your withdraw amount: "))

    if deposit > 0:
        display_balance += deposit
        print(f"You deposited {deposit}. New balance is: {display_balance}")

    if withdraw > 0:
        if withdraw <= display_balance:
            display_balance -= withdraw
            print(f"You withdrew {withdraw}. New balance is: {display_balance}")
        else:
            print("Insufficient balance!")

else:
    print("Sorry, you entered the wrong pin")

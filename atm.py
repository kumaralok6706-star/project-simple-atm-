PIN = "1234"
balance = 1000
def login():
    for i in range(3):
        pin = input("Enter ATM PIN: ")
        if pin == PIN:
            print("\nLogin Successful!")
            return True
        else:
            print("Wrong PIN")
    print("Too many incorrect attempts.")
    return False

def check_balance():
    print("Current Balance: Rs.", balance)

def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    if amount > 0:
        balance += amount
        print("Deposit Successful!")
        print("Updated Balance: Rs.", balance)
    else:
        print("Invalid amount")

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    if amount <= balance:
        balance -= amount
        print("Withdrawal Successful!")
        print("Remaining Balance: Rs.", balance)
    else:
        print("Insufficient Balance")

if login():
    while True:
        print("\n------ ATM MENU ------")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you for using the ATM!")
            break
        else:
            print("Invalid Choice. Try Again.")

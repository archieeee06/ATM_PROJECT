sbalance = 10000
transactions = []

def display_balance():
    print("\nCurrent Balance: ₹", balance)

def deposit_money():
    global balance
    amount = float(input("Enter amount to deposit: ₹"))

    if amount > 0:
        balance += amount
        transactions.append(f"Deposited ₹{amount}")
        print("Amount deposited successfully.")
    else:
        print("Invalid amount.")

def withdraw_money():
    global balance
    amount = float(input("Enter amount to withdraw: ₹"))

    if amount <= 0:
        print("Invalid amount.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        transactions.append(f"Withdrawn ₹{amount}")
        print("Amount withdrawn successfully.")

def show_statement():
    print("\n----- Transaction Statement -----")

    if len(transactions) == 0:
        print("No transactions found.")
    else:
        for t in transactions:
            print(t)

balance = 5000

def menu():
    print("\n--- ATM Simulation ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        print(f"Your balance is: ₹{balance}")
    elif choice == "2":
        amount = int(input("Enter amount to deposit: "))
        balance += amount
        print("Amount deposited successfully.")
    elif choice == "3":
        amount = int(input("Enter amount to withdraw: "))
        if amount <= balance:
            balance -= amount
            print("Please collect your cash.")
        else:
            print("Insufficient balance.")
    elif choice == "4":
        print("Thank you for using the ATM.")
        break
    else:
        print("Invalid choice.")

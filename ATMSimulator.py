balance = 1000

while True:

    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        print("\nYour balance is:", balance)

    elif choice == 2:
        amount = int(input("\nEnter amount to deposit: "))
        balance = balance + amount
        print("Amount deposited successfully.")
        print("Updated balance:", balance)

    elif choice == 3:
        amount = int(input("\nEnter amount to withdraw: "))
        if amount <= balance:
            balance = balance - amount
            print("Please collect your cash.")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance.")

    elif choice == 4:
        print("\nThank you for using the ATM.")
        break

    else:
        print("\nInvalid choice. Try again.")
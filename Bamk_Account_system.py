balance = 0

while True:
    print("\n1. Deposit")
    print("2. withdraw")
    print("3. check Balance")
    print("4. Exit")

    choice = input("choose: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        balance += amount
        print("Deposit successful.")

    elif choice == "2":
        amount = float(input("Enter amount: "))
         
        if amount <= balance:
            balance -= amount
            print("withdrawal successful.")
        else:
            print("Insufficient balance.")
    
    elif choice == "3":
        print("current Balance:", balance)

    elif choice =="4":
        break 

    else:
        print("Invalid choice.")
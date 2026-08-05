expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append(4(name, amount))
        print("Expense added!")

    elif choice == "2":
        print("\nYour Expenses:")
        for e in expenses:
            print(e[0], ":", e[1])

    elif choice == "3":
        total = sum(e[1] for e in expenses)
        print("Total खर्च:", total)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
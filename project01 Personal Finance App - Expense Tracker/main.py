# expense tracker

expensesList = []  # list of expenses in form of dict
print("Welcome to Expense Tracker: Try to spend less money")

while True:
    print("\n====MENU====")
    print("1. Add Expense")
    print("2. View all Expenses")
    print("3. View total spend")
    print("4. Exit")

    try:
        choice = int(input("Please enter your choice: "))
    except ValueError:
        print("Please enter a number (1-4) only.")
        continue

    if choice == 1:
        date = input("Enter the date when you spent money: ")
        category = input("Enter the type (food, travel, makeup, books): ")
        description = input("Enter more information as description: ")

        try:
            amount = float(input("Enter the amount: "))
        except ValueError:
            print("Amount must be a number. Expense not added.")
            continue

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expensesList.append(expense)
        print("\nDone bro, expense added successfully")

    # view all expenses
    elif choice == 2:
        if len(expensesList) == 0:
            print("No expenses added. Go add an expense first.....")
        else:
            print("========== These are your expenses ==========")
            count = 1
            for eachspend in expensesList:
                print(f"Spend no {count} -> {eachspend['date']}, {eachspend['category']}, {eachspend['description']}, Rs.{eachspend['amount']}")
                count = count + 1

    # view total spending
    elif choice == 3:
        total = 0
        for eachspend in expensesList:
            total = total + eachspend["amount"]
        print("\nTotal spend =", total)

    # exit
    elif choice == 4:
        print("Thank you for using my tracker")
        break

    else:
        print("Invalid choice. Try again")
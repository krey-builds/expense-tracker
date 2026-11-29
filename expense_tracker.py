expenses = []   # a list; each expense is a dictionary


def add_expense(category, amount):
    expenses.append({"category": category, "amount": amount})


def total_spent():
    total = 0
    for e in expenses:
        total += e["amount"]
    return total


def show_all():
    if not expenses:
        print("No expenses yet.")
    for e in expenses:
        print(e["category"], "-", e["amount"])


while True:
    print("\n1. Add expense   2. Show all   3. Total   4. Quit")
    choice = input("Choose: ")

    if choice == "1":
        category = input("Category (food, travel...): ")
        try:
            amount = float(input("Amount: "))
            add_expense(category, amount)
            print("Added!")
        except ValueError:
            print("Please type a number, like 250")
    elif choice == "2":
        show_all()
    elif choice == "3":
        print("Total spent:", total_spent())
    elif choice == "4":
        break
    else:
        print("Choose 1, 2, 3 or 4")

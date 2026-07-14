import datetime
import json

running = True

def save_expenses(expenses):
    with open ("expenses.json", "w" ) as f:
        json.dump(expenses, f)

def load_expenses():
    try:
        with open ("expenses.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("no expenses found. ")
        return []
    
expenses = load_expenses()
    
def add_expense(expenses):
    item = input("What did you spend on: ")
    cost = float(input("What is the cost: "))
    expense = {"item" : item, "cost" : cost, "date" : str(datetime.date.today())}
    expenses.append(expense)

    save_expenses(expenses)

def list_expense(expenses):
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['item']} - {expense['cost']:.2f}, - {expense['date']}")

def delete_expense(expenses):
    if not expenses:
        print("No expenses to delete. ")
        return
    
    list_expense(expenses)

    choice = input("Which number do you want deleted? ")

    if not choice.isdigit():
        print("Please enter a valid number. ")
        return
    
    number = int(choice)

    if number < 1 or number > len(expenses):
        print("That numnber is not in the list. ")
        return

    removed = expenses.pop(number - 1)
    print(f"Deleted: {removed['item']}")

    save_expenses(expenses)


               
while running:

    print("Welcome to a simple Expense Tracker.")
    print("1. add")
    print("2. list")
    print("3. delete")
    print("4. quit")

    choice = input("What do you want to do? Type 1 - 4: ")

    if choice == "1":
        print("You chose add. ")
        add_expense(expenses)
    elif choice == "2":
        print("You chose list.")
        list_expense(expenses)
    elif choice == "3":
        print("You chose delete.")
        delete_expense(expenses)

    elif choice == "4":
        print("You chose quit.")
        running = False
    else:
        print("Wrong input")

    


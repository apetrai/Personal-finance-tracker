import categories


def main_menu():
    choice = -1

    while choice != 0:
        print("Welcome to the finance tracker! Select from a list of avialable options below: \n")
        print("1. Perform a basic calculation: (Income-Expenses)")
        print("2. See previous calculations")
        print("3. Categorise Incomes and Expenses (perform an advanced calculation) \n")
        print("0. Exit")

        try:
            choice = int(input())
        except Exception:
            print("Must be a number!")


        if choice == 1:
            Basic_calculation()
        elif choice == 2:
            see_previous_calcs()
        elif choice == 3:
            Advanced_calculation()
        elif choice == 0:
            break
        else:
            print("Illegal option, try again!")
            continue

    return


# Performs a basic income-expense calculation
#
def Basic_calculation(): 
    print("Enter your income: ")
    income = float(input())
    print("Enter your expenses: ")
    expenses = float(input())
    total = float(income-expenses)
    print("Your Profit / (Loss) is: ", total, "\n\n")
    return
# End Basic_calculation()

def see_previous_calcs():
    return

# Lets the user categorise their incomes and expenses and prints a summary.
#
def Advanced_calculation():
    Expenses = []
    Incomes = []
    quit = False

    while not quit:
        print("Are you adding an income (i) or expense (e)? Type P to print and go back to the main menu.")
        choice = input()
        if choice == "i":
            print("Income amount: ")
            amount = input()
            print("Category type: ")
            category = input()
            print("Description: ")
            description = input()
            income = categories.Income(amount, category, description)
            Incomes.append(income)
        elif choice == "e":
            print("Expense amount: ")
            amount = input()
            print("Category type: ")
            category = input()
            print("Description: ")
            description = input()
            expense = categories.Expense(amount, category, description)
            Expenses.append(expense)
        elif choice == "P":
            for x in Expenses:
                x.printType()
            for y in Incomes:
                y.printType()
            quit = True
        else: print("Invalid input, try again!")
    return
# End Advanced_calculation()

main_menu()

def Basic_calculation(): 
    print("Enter your income: ")
    income = float(input())
    print("Enter your expenses: ")
    expenses = float(input())
    total = float(income-expenses)
    print("Your Profit / (Loss) is: ", total)
    return

Basic_calculation()
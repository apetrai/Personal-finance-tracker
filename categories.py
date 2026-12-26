class Details:
    def printType(self):
        print("Amount: {amount}" .format(amount=self.amount))
        print("Type: {type}" .format(type=self.category))

class Expense(Details):
    def __init__(self, amount, category, description):
        self.amount = amount 
        self.category = category
        self.description = description


class Income(Details):
    def __init__(self, amount, category, description):
        self.amount = amount 
        self.category = category
        self.description = description
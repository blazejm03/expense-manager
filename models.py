class Expense:
    def __init__(self, amount, category, date, description):
        self.amount = amount
        self.category = category
        self.date = date
        self.description = description

    def get_data(self):
        return (self.amount, self.category, self.date, self.description)
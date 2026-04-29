class Expense:
    def __init__(self, e_id, date, description, amount):
        self.id = e_id
        self.date = date
        self.description = description
        self.amount = amount


class Expense_Manager:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses else []
    
    def add_expense(self):
        pass

    def update_expense(self):
        pass

    def delete_expense(self):
        pass

    def summary(self):
        # List all expenses
        # View summary 
        # View summary per month 
        pass

    def export_csv(self):
        pass

    
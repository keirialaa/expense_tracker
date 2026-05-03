class Expense:
    def __init__(self, e_id, date, description, amount):
        self.id = e_id
        self.date = date
        self.description = description
        self.amount = amount


class Expense_Manager:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses else []


    def _get_next_id(self):
        """
        Helper to calculate the next ID.
        """
        if not self.expenses:
            return 1
        return self.expenses[-1].id + 1
    

    def add_expense(self, date, description, amount):
        pass 

    def update_expense(self, e_id, description, amount):
        pass

    def delete_expense(self, e_id):
        pass

    def summary(self):
        # List all expenses
        # View summary 
        # View summary per month 
        pass

    def export_csv(self):
        pass

    
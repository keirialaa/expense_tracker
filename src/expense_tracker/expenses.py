class Expense:
    def __init__(self, e_id, date, description, amount):
        self.id = e_id
        self.date = date
        self.description = description
        self.amount = amount
    

    def __str__(self):
        return f"{self.id} {self.date} {self.description} ${self.amount}"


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
        """
        Adds a new entry and assigns an ID automatically. 
        """
        e_id = self._get_next_id()
        new_expense = Expense(e_id, date, description, amount)
        self.expenses.append(new_expense)
        print(f"{new_expense.description} added ✅ (ID: {new_expense.id})")
        return e_id

    def update_expense(self, e_id, description, amount):
        """
        Finds an expense by ID and updates only the provided fields.
        """
        for exp in self.expenses:
            if exp.id == e_id:
                if description:
                    exp.description = description
                if amount:
                    exp.amount = amount
                print(f"Entry {exp.id} updated: {exp.description} - {exp.amount} ✅")
            else:
                print(f"❌ Entry with ID {e_id} not found")
                return False 


    def delete_expense(self, e_id):
        """
        Finds an expense by ID and deletes it.
        """
        initial_length = len(self.expenses)
        self.expenses = [exp for exp in self.expenses if exp.id != e_id]
        
        if len(self.expenses) < initial_length:
            print(f"Expense {e_id} deleted ✅")
            return True
        print(f"❌ Entry with ID {e_id} not found.")
        return False


    def list(self):
        """
        Lists all expenses. 
        """
        print("ID Date Description Amount")
        for exp in self.expenses:
            print(exp)
        

    def summary(self, month):
        # Print total expenses
        exp_sum = 0
        if not month:
            for exp in self.expenses:
                exp_sum += exp.amount
            print(f"Total expenses: ${exp_sum}")

        # Print total expenses in the given month
        else:
            for exp in self.expenses:
                if exp.date.month == month:
                    exp_sum += exp.amount
            print(f"Total expenses this month: ${exp_sum}")
            

    def export_csv(self):
        pass

    
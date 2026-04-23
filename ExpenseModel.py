class ExpenseModel:
    def __init__(self):
        self.expenses = {}
        self._id_counter = 1

# - возможность добавить новый расход
    def add_expense(self, amount):
        self.expenses[self._id_counter] = amount
        self._id_counter += 1
        return self._id_counter - 1
 
# - удаление существующего расхода по id
    def delete_expense(self, expense_id):
        if expense_id in self.expenses:
            del self.expenses[expense_id]
            return True
        return False

# - запрос списка расходов
    def get_all_expenses(self):
        return self.expenses

# - вывод общей суммы расходов
    def get_total_sum(self):
        return sum(self.expenses.values())




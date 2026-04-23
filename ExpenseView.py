class ExpenseView:
    def show_menu(self):
        print("--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. Delete expense by ID")
        print("3. Show all expenses")
        print("4. Show total sum")
        print("5. Exit")
        return input("Choose an option: ")
    
    def get_expense_amount(self):
        return float(input("Enter amount: "))
    
    def get_expense_id(self):
        return int(input("Enter expense ID: "))
    
    def show_expenses(self, expenses):
        if not expenses:
            print("No expenses found")
        else:
            for eid, amount in expenses.items():
                print(f"{eid} | {amount}")

    def show_total(self, total):
        print(f"Total spending: {total}")

    def show_message(self, message):
        print(f"-> {message}")    

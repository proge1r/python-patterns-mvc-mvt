class ExpenseController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def run(self):
        while True:
            choice = self.view.show_menu()

            if choice == "1":
                amount = self.view.get_expense_amount()
                new_id = self.model.add_expense(amount)
                self.view.show_message(f"Added! New ID: {new_id}")

            elif choice == "2":
                eid = self.view.get_expense_id()
                if self.model.delete_expense(eid):
                    self.view.show_message("Deleted successfully")
                else:
                    self.view.show_message("ID not found")

            elif choice == "3":
                expenses =self.model.get_all_expenses()
                self.view.show_expenses(expenses)
            
            elif choice == "4":
                total = self.model.get_total_sum()
                self.view.show_total(total)

            elif choice == "5":
                break
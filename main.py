from ExpenseModel import ExpenseModel
from ExpenseView import ExpenseView
from ExpenseController import ExpenseController

from RecipeBook.RecipeModel import RecipeModel
from RecipeBook.RecipeView import RecipeView

from Movie.MovieModel import MovieModel
from Movie.MovieView import MovieView


def main():
    while True:
        print("1. Expense Tracker (MVC)")
        print("2. Recipe Book (MVT)")
        print("3. Movie Catalog (MVT)")
        print("4. Exit")
        
        choice = input("Select task: ")

        if choice == "1":
            # Task 1
            print("\n--- Task 1 ---")
            e_model = ExpenseModel()
            e_view = ExpenseView()
            e_controller = ExpenseController(e_model, e_view)
            e_controller.run()

        elif choice == "2":
            # Task 2
            print("\n--- Task 2 ---")
            r_model = RecipeModel()
            r_view = RecipeView(r_model)
            r_view.run()

        elif choice == "3":
            # Task 3
            print("\n--- Task 3 ---")
            m_model = MovieModel()
            m_view = MovieView(m_model)
            m_view.run()
        elif choice == "4":
            break

if __name__ == "__main__":
    main()
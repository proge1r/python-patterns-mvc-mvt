from RecipeModel import RecipeModel
from RecipeTemplates import RecipeTemplates

class RecipeView:
    def __init__(self, model):
        self.model = model
        self.templates = RecipeTemplates()

    def run(self):
        while True:
            print("\n--- Cookbook MVT ---")
            print("1. List all recipes")
            print("2. View full recipe")
            print("3. Add new recipe")
            print("4. Delete recipe")
            print("5. Edit recipe")
            print("6. Exit")
            
            choice = input("Select an option: ")

            if choice == "1":
                self.templates.list_all_template(self.model.recipes)
            
            elif choice == "2":
                rid = input("Enter recipe ID: ")
                recipe = self.model.recipes.get(rid)
                if recipe:
                    self.templates.full_recipe_template(recipe)
                else:
                    print("-> Error: Recipe not found.")

            elif choice == "3":
                title = input("Title: ")
                desc = input("Description: ")
                ingr = input("Ingredients: ")
                inst = input("Instructions: ")
                new_id = self.model.add_recipe(title, desc, ingr, inst)
                print(f"-> Success! Recipe added with ID: {new_id}")

            elif choice == "4":
                rid = input("Enter ID to delete: ")
                if self.model.delete_recipe(rid):
                    print("-> Recipe deleted.")
                else:
                    print("-> Error: ID not found.")

            elif choice == "5":
                rid = input("Enter ID to edit: ")
                if rid in self.model.recipes:
                    print("(Leave empty to keep current value)")
                    t = input("New Title: ")
                    d = input("New Description: ")
                    ig = input("New Ingredients: ")
                    is_ = input("New Instructions: ")
                    self.model.update_recipe(rid, t, d, ig, is_)
                    print("-> Recipe updated!")
                else:
                    print("-> Error: ID not found.")

            elif choice == "6":
                print("Goodbye!")
                break

if __name__ == "__main__":
    model = RecipeModel()
    app = RecipeView(model)
    app.run()
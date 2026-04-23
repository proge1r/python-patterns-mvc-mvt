class RecipeTemplates:
    @staticmethod
    def list_all_template(recipes):
        print("\n --- Recipe List ---")
        if not recipes:
            print("The recipe book is empty")
        else:
            for rid, info in recipes.items():
                print(f"{rid} | {info['title']}")

    @staticmethod
    def full_recipe_template(recipe):
        print("\n" + "-"*40)
        print(f"RECIPE: {recipe['title'].upper()}")
        print(f"Description: {recipe['description']}")
        print(f"Ingredients: {recipe['ingredients']}")
        print(f"Instructions: {recipe['instructions']}")
        print("-"*40)

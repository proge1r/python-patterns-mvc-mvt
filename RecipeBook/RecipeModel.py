import json
import os

class RecipeModel:
    def __init__(self, filename='recipes.json'):
        self.filename = filename
        self.recipes = self._load_data()

    def _load_data(self):
        if os.path.exists(self):
            with open(self.filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def _save_data(self):
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.recipes, f, ensure_ascii=False, indent=4)

    def add_recipe(self, title, desc, ingredients, instructions):
        recipe_id = str(len(self.recipes) + 1)
        self.recipes[recipe_id] = {
            "title": title, 
            "description": desc, 
            "ingredients": ingredients, 
            "instructions": instructions
        }
        self._save_data()
        return recipe_id
    
    def delete_recipe(self, rid):
        if rid in self.recipes:
            del self.recipes[rid]
            self._save_data()
            return True
        return False
    
    def update_recipe(self, rid, title=None, desc=None, ingr=None, inst=None):
        if rid in self.recipes:
            if title: self.recipes[rid]['title'] = title
            if desc: self.recipes[rid]['description'] = desc
            if ingr: self.recipes[rid]['ingredients'] = ingr
            if inst: self.recipes[rid]['instructions'] = inst
            self._save_data()
            return True
        return False
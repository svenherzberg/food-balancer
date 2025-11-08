import json
from pathlib import Path
from typing import List
from .types import RecipeData, IngredientData
from .recipe import Recipe


class Recipes:
    def __init__(self, recipes: List[Recipe]):
        self.recipes = recipes

    @classmethod
    def from_file(cls, path: str) -> "Recipes":
        p = Path(path)
        content = json.loads(p.read_text(encoding="utf-8"))
        raw = content.get("recipes", [])
        recipes = []
        for r in raw:
            # map raw dicts to RecipeData using IngredientData
            ingredients = [IngredientData(amount=i.get("amount", 0), unit=i.get("unit", "g"), name=i.get("name", "")) for i in r.get("ingredients", [])]
            macros = r.get("macros")
            rd = RecipeData(title=r.get("title", ""), ingredients=ingredients, servings=r.get("servings", 1), macros=macros)
            recipes.append(Recipe(rd))
        return cls(recipes)


__all__ = ["Recipes"]

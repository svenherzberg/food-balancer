from typing import Dict
from .types import Macro, RecipeData
from .ingredient import Ingredient

# Per-100g macro lookup (simplified). Replace with DB in production.
MacroPer100g = Dict[str, float]

from pathlib import Path
import json
import os

# Resolve DB path in order of precedence:
# 1. environment variable FOOD_DB_PATH (points to a JSON file)
# 2. experiments/food_data_base_normalized.json
# 3. experiments/food_data_base.json
# 4. experiments/food_database.json (raw values; we'll compute per-100g calories)
_base_dir = Path(__file__).resolve().parents[1] / 'experiments'
_env_path = os.environ.get('FOOD_DB_PATH')
_paths = []
if _env_path:
    _paths.append(Path(_env_path))
_paths.extend([
    _base_dir / 'food_data_base_normalized.json',
    _base_dir / 'food_data_base.json',
    _base_dir / 'food_database.json',
])

LOADED_LOOKUP: Dict[str, Dict[str, float]] = {}
_used_source = None
for p in _paths:
    if not p.exists():
        continue
    try:
        data = json.loads(p.read_text(encoding='utf-8'))
    except Exception:
        continue
    # If the file has 'per100' mapping, use it directly
    if isinstance(data, dict) and 'per100' in data:
        LOADED_LOOKUP = data.get('per100', {})
        _used_source = str(p)
        break
    # If the file is the raw food_database structure, compute per100 from it
    if isinstance(data, dict) and 'naehrwerte_pro_100g' in data:
        entries = data.get('naehrwerte_pro_100g', [])
        for e in entries:
            name = e.get('name')
            fat = float(e.get('fett_g', 0) or 0)
            protein = float(e.get('protein_g', 0) or 0)
            carbs = float(e.get('kohlenhydrate_g', 0) or 0)
            calories = round(fat * 9 + protein * 4 + carbs * 4, 1)
            LOADED_LOOKUP[name] = {'calories': calories, 'protein': round(protein, 1), 'carbs': round(carbs, 1), 'fat': round(fat, 1)}
        _used_source = str(p)
        break

if not LOADED_LOOKUP:
    raise FileNotFoundError('No usable food DB found. Place a JSON DB in experiments/ and/or set FOOD_DB_PATH.')

print(f'Using food DB: {_used_source}')

# FINAL_LOOKUP is whatever we loaded from disk (no hardcoded defaults)
FINAL_LOOKUP: Dict[str, Dict[str, float]] = LOADED_LOOKUP



class Recipe:
    def __init__(self, data: RecipeData, lookup: Dict[str, Dict[str, float]] = None):
        self.title = data.title
        # use provided lookup or the merged FINAL_LOOKUP
        self.lookup = lookup if lookup is not None else FINAL_LOOKUP
        self.servings = getattr(data, "servings", 1)
        # create Ingredient instances with callback to update macros
        self.ingredients = [Ingredient.from_dict({"amount": i.amount, "unit": i.unit, "name": i.name}, on_change=self._on_ingredient_change) for i in data.ingredients]
        # if recipe provides explicit macros, use them and mark as manual
        provided = getattr(data, "macros", None)
        if provided:
            try:
                self.macros = Macro(calories=float(provided.get("calories", 0)), protein=float(provided.get("protein", 0)), carbs=float(provided.get("carbs", 0)), fat=float(provided.get("fat", 0)))
                self.manual_macros = True
            except Exception:
                self.macros = Macro()
                self.manual_macros = False
        else:
            self.macros = Macro()
            self.manual_macros = False
            self.update_macros()

    def _on_ingredient_change(self, ing: Ingredient) -> None:
        # called whenever one ingredient changes
        if self.manual_macros:
            # do not override manual/book macros; keep them intact
            # could log or mark as inconsistent if needed
            return
        self.update_macros()

    def update_macros(self) -> None:
        total = Macro()
        for ing in self.ingredients:
            per100 = self.lookup.get(ing.name, {"calories": 0, "protein": 0, "carbs": 0, "fat": 0})
            factor = ing.amount / 100.0
            total.calories += per100["calories"] * factor
            total.protein += per100["protein"] * factor
            total.carbs += per100["carbs"] * factor
            total.fat += per100["fat"] * factor
        # round to sensible precision
        self.macros = Macro(calories=round(total.calories, 1), protein=round(total.protein, 1), carbs=round(total.carbs, 1), fat=round(total.fat, 1))

    def set_ingredient_amount(self, name: str, amount: float) -> None:
        for ing in self.ingredients:
            if ing.name == name:
                ing.set_amount(amount)
                return
        raise ValueError(f"Ingredient not found: {name}")

    def to_dict(self) -> dict:
        return {"title": self.title, "servings": self.servings, "ingredients": [i.to_dict() for i in self.ingredients], "macros": self.macros}

    def macros_per_person(self) -> Macro:
        if not self.servings or self.servings <= 0:
            return self.macros
        return Macro(calories=round(self.macros.calories / self.servings, 1),
                     protein=round(self.macros.protein / self.servings, 1),
                     carbs=round(self.macros.carbs / self.servings, 1),
                     fat=round(self.macros.fat / self.servings, 1))


__all__ = ["Recipe", "DEFAULT_LOOKUP"]

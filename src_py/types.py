from dataclasses import dataclass
from typing import List
from typing import Optional


@dataclass
class IngredientData:
    amount: float
    unit: str
    name: str


@dataclass
class Macro:
    calories: float = 0.0  # kcal
    protein: float = 0.0   # g
    carbs: float = 0.0     # g
    fat: float = 0.0       # g


@dataclass
class RecipeData:
    title: str
    ingredients: List[IngredientData]
    servings: int = 1
    macros: Optional["Macro"] = None

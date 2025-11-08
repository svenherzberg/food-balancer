from typing import Callable, Optional
from .types import IngredientData

OnChange = Callable[["Ingredient"], None]


class Ingredient(IngredientData):
    def __init__(self, amount: float, unit: str, name: str, on_change: Optional[OnChange] = None):
        super().__init__(amount=amount, unit=unit, name=name)
        self._on_change = on_change

    @classmethod
    def from_dict(cls, data: dict, on_change: Optional[OnChange] = None) -> "Ingredient":
        return cls(amount=data.get("amount", 0), unit=data.get("unit", "g"), name=data.get("name", ""), on_change=on_change)

    def set_amount(self, amount: float) -> None:
        if self.amount != amount:
            self.amount = amount
            if self._on_change:
                self._on_change(self)

    def to_dict(self) -> dict:
        return {"amount": self.amount, "unit": self.unit, "name": self.name}

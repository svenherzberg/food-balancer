"""CLI to load experiments/sample_day.json and demonstrate automatic macro updates."""
from pathlib import Path
from .recipes import Recipes


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_file = root / "experiments" / "sample_day.json"
    print(f"Loading {data_file}")

    recipes_container = Recipes.from_file(str(data_file))

    print("\nInitial macros for recipes (per person):\n")
    for r in recipes_container.recipes:
        print(r.title, f"(servings: {getattr(r, 'servings', 1)})")
        print("  Macros per person:", r.macros_per_person())

    # Demonstrate automatic macro update: change first recipe's first ingredient amount
    if recipes_container.recipes:
        first = recipes_container.recipes[0]
        if first.ingredients:
            ing = first.ingredients[0]
            print("\nChanging amount of", ing.name, "from", ing.amount, "to", ing.amount + 50)
            first.set_ingredient_amount(ing.name, ing.amount + 50)
            print("Updated macros for", first.title, ": per person ->", first.macros_per_person())


if __name__ == "__main__":
    main()

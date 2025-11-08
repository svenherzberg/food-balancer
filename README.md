# food-balancer — minimal example

This small example demonstrates:

- Loading `experiments/sample_day.json` into a `Recipes` object.
- Each `Recipe` contains `Ingredient` objects and a computed `macros` attribute.
- When an ingredient amount is changed via `setIngredientAmount`, the recipe recomputes its macros automatically.

How to run (in the devcontainer/workspace):

```bash
npm install
npm run start
```

The CLI prints initial macros for each recipe and demonstrates updating an ingredient amount and the resulting macro recalculation.

Notes / assumptions:
- The example uses a small in-file macro lookup (`src/recipe.ts`) with per-100g values for some ingredients. For a production app you would replace this with a proper food database.

Python usage
----------------
An equivalent Python implementation is provided under `src_py/`.

Run the Python example (requires Python 3.8+):

```bash
# optionally create a virtual environment
python -m venv .venv
.venv/bin/pip install -r requirements.txt

# run the example
python -m src_py.main
```

The Python script loads `experiments/sample_day.json` into `Recipes` and demonstrates automatic macro recalculation when changing an ingredient amount.
# food-balancer
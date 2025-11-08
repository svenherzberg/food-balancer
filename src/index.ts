import path from 'path';
import Recipes from './recipes';

async function main() {
  const file = path.resolve(__dirname, '..', 'experiments', 'sample_day.json');
  console.log('Loading', file);
  const recipesContainer = await Recipes.fromFile(file);

  console.log('\nInitial macros for recipes:\n');
  for (const r of recipesContainer.recipes) {
    console.log(r.title);
    console.log('  Macros:', r.macros);
  }

  // Demonstrate automatic macro update: change first recipe's first ingredient amount
  const first = recipesContainer.recipes[0];
  if (first && first.ingredients.length > 0) {
    const ing = first.ingredients[0];
    console.log('\nChanging amount of', ing.name, 'from', ing.amount, 'to', ing.amount + 50);
    first.setIngredientAmount(ing.name, ing.amount + 50);
    console.log('Updated macros for', first.title, ':', first.macros);
  }
}

main().catch(err => {
  console.error('Error:', err);
  process.exit(1);
});

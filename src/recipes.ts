import fs from 'fs/promises';
import { RecipeData } from './types';
import Recipe, { DEFAULT_LOOKUP } from './recipe';

export class Recipes {
  recipes: Recipe[];

  constructor(recipes: Recipe[]) {
    this.recipes = recipes;
  }

  static async fromFile(path: string) {
    const content = await fs.readFile(path, 'utf-8');
    const parsed = JSON.parse(content) as { recipes: RecipeData[] };
    const recipes = parsed.recipes.map(r => new Recipe(r, DEFAULT_LOOKUP));
    return new Recipes(recipes);
  }
}

export default Recipes;

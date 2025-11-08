export interface IngredientData {
  amount: number;
  unit: string;
  name: string;
}

export interface Macro {
  calories: number; // kcal
  protein: number; // g
  carbs: number; // g
  fat: number; // g
}

export interface RecipeData {
  title: string;
  ingredients: IngredientData[];
}

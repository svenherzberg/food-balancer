import { Ingredient } from './ingredient';
import { Macro, RecipeData } from './types';

// Simple per-100g macro lookup. In a real app this would be a database or API.
export type MacroPer100g = { calories: number; protein: number; carbs: number; fat: number };

const DEFAULT_MACRO: MacroPer100g = { calories: 0, protein: 0, carbs: 0, fat: 0 };

export const DEFAULT_LOOKUP: Record<string, MacroPer100g> = {
  // a few example mappings (per 100g)
  "Haselnusskerne": { calories: 628, protein: 14.1, carbs: 16.7, fat: 60.8 },
  "Pekannusskerne (oder Walnüsse)": { calories: 691, protein: 9.2, carbs: 13.9, fat: 72 },
  "kernige Haferflocken": { calories: 389, protein: 16.9, carbs: 66.3, fat: 6.9 },
  "geschrotete Leinsamen": { calories: 534, protein: 18.3, carbs: 28.9, fat: 42.2 },
  "Rapsöl": { calories: 884, protein: 0, carbs: 0, fat: 100 },
  "Ahornsirup": { calories: 260, protein: 0, carbs: 67, fat: 0 },
  "Nektarine": { calories: 44, protein: 1, carbs: 10, fat: 0.3 },
  "Kiwi": { calories: 61, protein: 1.1, carbs: 14.7, fat: 0.5 },
  "Himbeeren": { calories: 52, protein: 1.2, carbs: 11.9, fat: 0.7 },
  "getrocknete Cranberrys": { calories: 325, protein: 0.1, carbs: 82, fat: 1.2 },
  "Limette (Frucht inkl. Saft und Abrieb, ca. 1 Stück)": { calories: 30, protein: 0.7, carbs: 10.5, fat: 0.2 },
  "körniger Frischkäse (Hüttenkäse, Halbfettstufe)": { calories: 98, protein: 11.1, carbs: 3.4, fat: 4.3 },
  // vegetables and others
  "Kichererbsennudeln (z. B. Spirelli oder Casarecce)": { calories: 360, protein: 20, carbs: 50, fat: 6 },
  "Möhre": { calories: 41, protein: 0.9, carbs: 9.6, fat: 0.2 },
  "Blumenkohl (ohne Grün)": { calories: 25, protein: 1.9, carbs: 5, fat: 0.3 },
  "Zucchini": { calories: 17, protein: 1.2, carbs: 3.1, fat: 0.3 },
  "rote Paprika": { calories: 31, protein: 1, carbs: 6, fat: 0.3 },
  "Zwiebel": { calories: 40, protein: 1.1, carbs: 9.3, fat: 0.1 },
  "Knoblauchzehe": { calories: 149, protein: 6.4, carbs: 33, fat: 0.5 },
  "Olivenöl": { calories: 884, protein: 0, carbs: 0, fat: 100 },
  "Dinkelvollkornmehl": { calories: 339, protein: 12.5, carbs: 67.1, fat: 2.5 },
  "ungesüßter Sojadrink": { calories: 33, protein: 3.3, carbs: 0.6, fat: 1.6 },
  "Hefeflocken": { calories: 350, protein: 50, carbs: 30, fat: 5 },
  "Zitronensaft": { calories: 22, protein: 0.3, carbs: 6.9, fat: 0.2 },
  "Petersilie (½ Bund)": { calories: 36, protein: 3, carbs: 6, fat: 0.8 },
  "Salz": DEFAULT_MACRO,
  "Pfeffer": DEFAULT_MACRO,
  // third recipe
  "Kohlrabi (2 Stück)": { calories: 27, protein: 1.7, carbs: 6, fat: 0.1 },
  "rote Zwiebel": { calories: 40, protein: 1.1, carbs: 9.3, fat: 0.1 },
  "Putenbrustfilet": { calories: 135, protein: 30, carbs: 0, fat: 1.5 },
  "rote Spitzpaprika": { calories: 31, protein: 1, carbs: 6, fat: 0.3 },
  "Ei (1 Stück)": { calories: 155, protein: 13, carbs: 1.1, fat: 11 },
  "Milch (1,5 % Fett)": { calories: 46, protein: 3.4, carbs: 4.8, fat: 1.5 },
  "Muskatnuss (frisch gerieben)": { calories: 525, protein: 6, carbs: 28, fat: 36 },
  "Paprikapulver edelsüß": { calories: 282, protein: 14, carbs: 54, fat: 13 },
  "geriebener Emmentaler (45 % Fett i. Tr.)": { calories: 371, protein: 25, carbs: 0.1, fat: 29 },
  "Petersilie (¼ Bund)": { calories: 36, protein: 3, carbs: 6, fat: 0.8 },
  "Fett für die Form": DEFAULT_MACRO
};

export class Recipe {
  title: string;
  ingredients: Ingredient[];
  macros: Macro;
  private lookup: Record<string, MacroPer100g>;

  constructor(data: RecipeData, lookup: Record<string, MacroPer100g> = DEFAULT_LOOKUP) {
    this.title = data.title;
    this.lookup = lookup;
    this.ingredients = data.ingredients.map(i => new Ingredient(i, () => this.updateMacros()));
    this.macros = { calories: 0, protein: 0, carbs: 0, fat: 0 };
    this.updateMacros();
  }

  // Recompute macros from current ingredients
  updateMacros() {
    const total = { calories: 0, protein: 0, carbs: 0, fat: 0 };
    for (const ing of this.ingredients) {
      const per100 = this.lookup[ing.name] ?? DEFAULT_MACRO;
      const factor = ing.amount / 100;
      total.calories += per100.calories * factor;
      total.protein += per100.protein * factor;
      total.carbs += per100.carbs * factor;
      total.fat += per100.fat * factor;
    }
    // round to sensible precision
    this.macros = {
      calories: Math.round(total.calories * 10) / 10,
      protein: Math.round(total.protein * 10) / 10,
      carbs: Math.round(total.carbs * 10) / 10,
      fat: Math.round(total.fat * 10) / 10
    };
  }

  setIngredientAmount(name: string, amount: number) {
    const ing = this.ingredients.find(i => i.name === name);
    if (!ing) throw new Error(`Ingredient not found: ${name}`);
    ing.setAmount(amount); // triggers updateMacros via callback
  }
}

export default Recipe;

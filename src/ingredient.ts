import { IngredientData } from './types';

export type IngredientChangeCallback = (ingredient: Ingredient) => void;

export class Ingredient implements IngredientData {
  amount: number;
  unit: string;
  name: string;
  private onChange?: IngredientChangeCallback;

  constructor(data: IngredientData, onChange?: IngredientChangeCallback) {
    this.amount = data.amount;
    this.unit = data.unit;
    this.name = data.name;
    this.onChange = onChange;
  }

  setAmount(newAmount: number) {
    if (this.amount !== newAmount) {
      this.amount = newAmount;
      if (this.onChange) this.onChange(this);
    }
  }

  toData() {
    return { amount: this.amount, unit: this.unit, name: this.name } as IngredientData;
  }
}

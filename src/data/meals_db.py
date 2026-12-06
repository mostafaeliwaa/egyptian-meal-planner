"""
Structured Egyptian meals catalog.
Loads meals from CSV and provides query functions.
"""
import csv
import json
from pathlib import Path
from typing import Dict, List, Optional, Set, TypedDict, Literal, Union
from dataclasses import dataclass
from enum import Enum

# Define types
class Allergen(str, Enum):
    GLUTEN = "gluten"
    DAIRY = "dairy"
    EGG = "egg"
    NUTS = "nuts"
    PEANUTS = "peanuts"
    SESAME = "sesame"
    FISH = "fish"
    SHELLFISH = "shellfish"
    SOY = "soy"

class DietTag(str, Enum):
    VEGAN = "vegan"
    VEGETARIAN = "vegetarian"
    HIGH_PROTEIN = "high_protein"
    HIGH_FIBER = "high_fiber"
    LOW_CARB = "low_carb"
    LOW_FAT = "low_fat"
    DIABETIC_FRIENDLY = "diabetic_friendly"
    HEART_HEALTHY = "heart_healthy"
    GLUTEN_FREE = "gluten_free"
    OMEGA3 = "omega3"
    KETO = "keto"
    PALEO = "paleo"
    MEDITERRANEAN = "mediterranean"

class MealCategory(str, Enum):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"

class Region(str, Enum):
    GENERAL = "general"
    ALEXANDRIAN = "alexandrian"
    SAIDI = "saidi"
    DELTA = "delta"
    CAIRO = "cairo"
    UPPER_EGYPT = "upper_egypt"

@dataclass
class Macros:
    """Macronutrients in grams."""
    protein_g: float
    carbs_g: float
    fat_g: float
    fiber_g: float

@dataclass
class Meal:
    """A single Egyptian meal."""
    id: str
    name_ar: str
    name_en: str
    category: MealCategory
    calories: int
    macros: Macros
    ingredients: List[str]
    allergens: List[Allergen]
    diet_tags: List[DietTag]
    prep_time_min: int
    portion_size_g: int
    region: Region
    popularity: int
    source_notes: str

class MealDB:
    """In-memory database of Egyptian meals."""
    
    def __init__(self, csv_path: Optional[str] = None):
        """
        Load meals from CSV.
        
        Args:
            csv_path: Path to meals.csv. If None, uses default location.
        """
        if csv_path is None:
            # Default path relative to this file
            base_dir = Path(__file__).parent.parent.parent
            csv_path = base_dir / "data" / "meals.csv"
        
        self.meals: Dict[str, Meal] = {}
        self._load_from_csv(csv_path)
    
    def _load_from_csv(self, csv_path: Path) -> None:
        """Parse CSV and populate meals dictionary."""
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    # Parse allergens
                    allergens_str = row.get('allergens', '')
                    allergens = []
                    if allergens_str:
                        for a in allergens_str.split('|'):
                            if a:
                                try:
                                    allergens.append(Allergen(a))
                                except ValueError:
                                    # Skip unknown allergens
                                    pass
                    
                    # Parse diet tags
                    diet_tags_str = row.get('diet_tags', '')
                    diet_tags = []
                    if diet_tags_str:
                        for tag in diet_tags_str.split('|'):
                            if tag:
                                try:
                                    diet_tags.append(DietTag(tag))
                                except ValueError:
                                    # Skip unknown tags
                                    pass
                    
                    # Parse ingredients
                    ingredients_str = row.get('ingredients', '')
                    ingredients = [i.strip() for i in ingredients_str.split('|') if i.strip()]
                    
                    # Create meal object
                    meal = Meal(
                        id=row['id'],
                        name_ar=row['name_ar'],
                        name_en=row['name_en'],
                        category=MealCategory(row['category']),
                        calories=int(row['calories']),
                        macros=Macros(
                            protein_g=float(row['protein_g']),
                            carbs_g=float(row['carbs_g']),
                            fat_g=float(row['fat_g']),
                            fiber_g=float(row['fiber_g'])
                        ),
                        ingredients=ingredients,
                        allergens=allergens,
                        diet_tags=diet_tags,
                        prep_time_min=int(row['prep_time_min']),
                        portion_size_g=int(row['portion_size_g']),
                        region=Region(row['region']),
                        popularity=int(row['popularity']),
                        source_notes=row.get('source_notes', '')
                    )
                    self.meals[meal.id] = meal
                except (KeyError, ValueError) as e:
                    print(f"Warning: Skipping row {row.get('id', 'unknown')} due to error: {e}")
    
    def get(self, meal_id: str) -> Optional[Meal]:
        """Get a meal by ID."""
        return self.meals.get(meal_id)
    
    def get_all(self) -> List[Meal]:
        """Get all meals."""
        return list(self.meals.values())
    
    def filter_by_category(self, category: MealCategory) -> List[Meal]:
        """Get all meals in a category."""
        return [m for m in self.meals.values() if m.category == category]
    
    def filter_by_allergen_free(self, excluded_allergens: List[Allergen]) -> List[Meal]:
        """Get meals that contain none of the excluded allergens."""
        excluded_set = set(excluded_allergens)
        return [
            m for m in self.meals.values()
            if not any(allergen in excluded_set for allergen in m.allergens)
        ]
    
    def filter_by_diet_tags(self, required_tags: List[DietTag]) -> List[Meal]:
        """Get meals that have all required diet tags."""
        required_set = set(required_tags)
        return [
            m for m in self.meals.values()
            if required_set.issubset(set(m.diet_tags))
        ]
    
    def filter_by_calorie_range(self, min_cal: int, max_cal: int) -> List[Meal]:
        """Get meals within calorie range."""
        return [m for m in self.meals.values() if min_cal <= m.calories <= max_cal]
    
    def search_by_ingredient(self, ingredient: str) -> List[Meal]:
        """Get meals containing ingredient (case-insensitive)."""
        ingredient_lower = ingredient.lower()
        return [
            m for m in self.meals.values()
            if any(ingredient_lower in ing.lower() for ing in m.ingredients)
        ]
    
    def get_calorie_summary(self) -> Dict[str, Dict[str, float]]:
        """Get calorie statistics per category."""
        import statistics
        summary = {}
        for category in MealCategory:
            cat_meals = self.filter_by_category(category)
            if cat_meals:
                cals = [m.calories for m in cat_meals]
                summary[category.value] = {
                    'count': len(cat_meals),
                    'min': min(cals),
                    'max': max(cals),
                    'mean': statistics.mean(cals),
                    'median': statistics.median(cals)
                }
        return summary
    
    def to_dict(self) -> Dict[str, dict]:
        """Convert all meals to dictionary format (for JSON serialization)."""
        return {
            meal_id: {
                'id': meal.id,
                'name_ar': meal.name_ar,
                'name_en': meal.name_en,
                'category': meal.category.value,
                'calories': meal.calories,
                'macros': {
                    'protein_g': meal.macros.protein_g,
                    'carbs_g': meal.macros.carbs_g,
                    'fat_g': meal.macros.fat_g,
                    'fiber_g': meal.macros.fiber_g
                },
                'ingredients': meal.ingredients,
                'allergens': [a.value for a in meal.allergens],
                'diet_tags': [t.value for t in meal.diet_tags],
                'prep_time_min': meal.prep_time_min,
                'portion_size_g': meal.portion_size_g,
                'region': meal.region.value,
                'popularity': meal.popularity,
                'source_notes': meal.source_notes
            }
            for meal_id, meal in self.meals.items()
        }

# Global instance for convenience
_db_instance: Optional[MealDB] = None

def get_db() -> MealDB:
    """Get or create the global meal database instance."""
    global _db_instance
    if _db_instance is None:
        _db_instance = MealDB()
    return _db_instance

def reload_db(csv_path: Optional[str] = None) -> MealDB:
    """Reload the global database from CSV."""
    global _db_instance
    _db_instance = MealDB(csv_path)
    return _db_instance

# Example usage
if __name__ == "__main__":
    db = get_db()
    print(f"Loaded {len(db.meals)} meals")
    
    # Example queries
    breakfasts = db.filter_by_category(MealCategory.BREAKFAST)
    print(f"Breakfast meals: {len(breakfasts)}")
    
    vegan_meals = db.filter_by_diet_tags([DietTag.VEGAN])
    print(f"Vegan meals: {len(vegan_meals)}")
    
    # Calorie summary
    summary = db.get_calorie_summary()
    for cat, stats in summary.items():
        print(f"{cat}: {stats['count']} meals, avg {stats['mean']:.0f} cal")
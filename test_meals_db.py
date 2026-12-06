import sys
sys.path.insert(0, '.')
from src.data.meals_db import get_db, MealCategory, DietTag, Allergen

def test_meals_db():
    db = get_db()
    print(f'Total meals loaded: {len(db.meals)}')
    
    breakfasts = db.filter_by_category(MealCategory.BREAKFAST)
    print(f'Breakfast meals: {len(breakfasts)}')
    
    vegan = db.filter_by_diet_tags([DietTag.VEGAN])
    print(f'Vegan meals: {len(vegan)}')
    
    # Test a specific meal
    meal = db.get('BR_001')
    if meal:
        print(f'BR_001: {meal.name_en}, {meal.calories} cal')
        print(f'  Ingredients: {meal.ingredients[:3]}...')
        print(f'  Diet tags: {[t.value for t in meal.diet_tags]}')
    
    # Test allergen-free
    gluten_free = db.filter_by_allergen_free([Allergen.GLUTEN])
    print(f'Gluten-free meals: {len(gluten_free)}')
    
    # Test calorie range
    low_cal = db.filter_by_calorie_range(100, 300)
    print(f'Meals 100-300 cal: {len(low_cal)}')
    
    # Test summary
    summary = db.get_calorie_summary()
    print('\nCalorie summary:')
    for cat, stats in summary.items():
        print(f'  {cat}: {stats["count"]} meals, avg {stats["mean"]:.0f} cal')
    
    return True

if __name__ == "__main__":
    test_meals_db()
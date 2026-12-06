import csv
import json
from typing import Dict, List, Any

def validate_meals():
    with open('meals plan/data/meals.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    errors = []
    warnings = []
    
    # Expected categories
    expected_categories = {'breakfast', 'lunch', 'dinner', 'snack'}
    
    # Expected regions
    expected_regions = {'general', 'alexandrian', 'saidi', 'delta', 'cairo', 'upper_egypt'}
    
    # Allowed allergens
    allowed_allergens = {'gluten', 'dairy', 'egg', 'nuts', 'peanuts', 'sesame', 'fish', 'shellfish', 'soy'}
    
    # Allowed diet tags
    allowed_diet_tags = {'vegan', 'vegetarian', 'high_protein', 'high_fiber', 'low_carb', 
                         'low_fat', 'diabetic_friendly', 'heart_healthy', 'gluten_free', 
                         'omega3', 'keto', 'paleo', 'mediterranean'}
    
    for i, row in enumerate(rows, start=2):  # start=2 for CSV line numbers (header is line 1)
        # Check required fields are present and non-empty
        required_fields = ['id', 'name_ar', 'name_en', 'category', 'calories']
        for field in required_fields:
            if not row.get(field):
                errors.append(f"Line {i}: Missing required field '{field}'")
        
        # Check ID format
        id_val = row.get('id', '')
        if id_val:
            prefix = id_val.split('_')[0] if '_' in id_val else ''
            if prefix not in {'BR', 'LU', 'DN', 'SN'}:
                warnings.append(f"Line {i}: ID '{id_val}' has unexpected prefix")
        
        # Check category validity
        category = row.get('category', '')
        if category and category not in expected_categories:
            errors.append(f"Line {i}: Invalid category '{category}'")
        
        # Check numeric fields
        try:
            calories = int(row.get('calories', 0))
            if calories <= 0 or calories > 2000:
                warnings.append(f"Line {i}: Calories {calories} seems unusual")
        except ValueError:
            errors.append(f"Line {i}: Invalid calories value '{row.get('calories')}'")
        
        for field in ['protein_g', 'carbs_g', 'fat_g', 'fiber_g', 'prep_time_min', 'portion_size_g', 'popularity']:
            val = row.get(field, '')
            if val:
                try:
                    float(val)
                except ValueError:
                    errors.append(f"Line {i}: Invalid numeric value for '{field}': '{val}'")
        
        # Check region
        region = row.get('region', '')
        if region and region not in expected_regions:
            warnings.append(f"Line {i}: Unknown region '{region}'")
        
        # Check allergens format
        allergens = row.get('allergens', '')
        if allergens:
            for allergen in allergens.split('|'):
                if allergen and allergen not in allowed_allergens:
                    warnings.append(f"Line {i}: Unknown allergen '{allergen}'")
        
        # Check diet tags format
        diet_tags = row.get('diet_tags', '')
        if diet_tags:
            for tag in diet_tags.split('|'):
                if tag and tag not in allowed_diet_tags:
                    warnings.append(f"Line {i}: Unknown diet tag '{tag}'")
        
        # Check ingredients format (should be pipe-separated)
        ingredients = row.get('ingredients', '')
        if not ingredients:
            warnings.append(f"Line {i}: No ingredients listed")
    
    # Summary
    print(f"Validation complete. Processed {len(rows)} meals.")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    
    if errors:
        print("\n--- ERRORS ---")
        for err in errors[:10]:  # Show first 10 errors
            print(err)
        if len(errors) > 10:
            print(f"... and {len(errors) - 10} more errors")
    
    if warnings:
        print("\n--- WARNINGS ---")
        for warn in warnings[:10]:  # Show first 10 warnings
            print(warn)
        if len(warnings) > 10:
            print(f"... and {len(warnings) - 10} more warnings")
    
    # Check for duplicate IDs
    ids = [row['id'] for row in rows if row.get('id')]
    if len(ids) != len(set(ids)):
        dup_counts = {}
        for id_val in ids:
            dup_counts[id_val] = dup_counts.get(id_val, 0) + 1
        duplicates = [id_val for id_val, count in dup_counts.items() if count > 1]
        print(f"\nDuplicate IDs found: {duplicates}")
    
    return len(errors) == 0

if __name__ == "__main__":
    success = validate_meals()
    exit(0 if success else 1)
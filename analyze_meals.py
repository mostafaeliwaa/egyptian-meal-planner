import csv
from collections import Counter

def analyze_meals():
    with open('meals plan/data/meals.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
    print(f"Total meals: {len(rows)}")
    
    # Count by category
    categories = Counter(row['category'] for row in rows)
    print("\nCategory distribution:")
    for cat, count in categories.items():
        print(f"  {cat}: {count}")
    
    # Check IDs
    ids = [row['id'] for row in rows]
    unique_ids = set(ids)
    print(f"\nUnique IDs: {len(unique_ids)}")
    
    # Check for duplicates
    if len(ids) != len(unique_ids):
        print("WARNING: Duplicate IDs found!")
        dup_counts = Counter(ids)
        duplicates = [id for id, count in dup_counts.items() if count > 1]
        print(f"Duplicate IDs: {duplicates}")
    
    # Check schema compliance
    required_fields = ['id', 'name_ar', 'name_en', 'category', 'calories',
                      'protein_g', 'carbs_g', 'fat_g', 'fiber_g', 'ingredients',
                      'allergens', 'diet_tags', 'prep_time_min', 'portion_size_g',
                      'region', 'popularity', 'source_notes']
    
    print("\nSchema compliance:")
    for field in required_fields:
        missing = sum(1 for row in rows if field not in row or row[field] == '')
        if missing > 0:
            print(f"  {field}: {missing} rows missing")
    
    # Sample first few rows
    print("\nSample rows:")
    for i, row in enumerate(rows[:3]):
        print(f"  {row['id']}: {row['name_en']} ({row['category']}) - {row['calories']} cal")
    
    return rows

if __name__ == "__main__":
    analyze_meals()
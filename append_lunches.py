import csv
import os

LUNCHES = [
    # Fish & Seafood (1-15)
    ["LU_001", "سمك بلطي مشوي بالردة مع سلطة خضراء", "Bran-Grilled Tilapia with Green Salad", "lunch", 280, 35, 12, 6, 4, "tilapia|wheat_bran|lemon|garlic|cumin|tomato|cucumber|lettuce", "fish|gluten", "low_fat|low_carb|high_protein|diabetic_friendly|heart_healthy", 20, 350, "general", 5, "250g tilapia + mixed salad, no oil"],
    ["LU_002", "سمك بلطي مشوي مع ٣ ملاعق أرز صيادية", "Grilled Tilapia with 3 tbs Sayadeya Rice", "lunch", 350, 37, 28, 7, 3, "tilapia|rice|onion|tomato_paste|cumin|lemon", "fish", "high_protein|diabetic_friendly", 30, 400, "general", 5, "Portion controlled rice"],
    ["LU_003", "سمك بوري سنجاري في الفرن", "Oven Baked Singari Mullet", "lunch", 410, 32, 10, 20, 3, "mullet|tomato|onion|bell_pepper|lemon|garlic|olive_oil", "fish", "high_protein|low_carb|omega3|heart_healthy", 35, 300, "alexandrian", 4, "Healthy fats from mullet"],
    ["LU_004", "سمك ماكريل مشوي في الفرن بالخضار", "Baked Mackerel with Vegetables", "lunch", 420, 30, 15, 22, 5, "mackerel|tomato|onion|bell_pepper|lemon|garlic", "fish", "high_protein|low_carb|omega3|heart_healthy", 30, 350, "general", 5, "High omega-3, baked not fried"],
    ["LU_005", "طاجن سبيط بالخضار دايت", "Light Cuttlefish Tagine", "lunch", 310, 28, 20, 8, 4, "cuttlefish|tomato_sauce|onion|garlic|celery", "shellfish", "low_fat|high_protein", 40, 300, "alexandrian", 3, "Cooked with minimal oil"],
    ["LU_006", "جمبري مشوي مع سلطة كينوا", "Grilled Shrimp with Quinoa Salad", "lunch", 340, 32, 25, 9, 6, "shrimp|quinoa|cucumber|tomato|lemon|olive_oil|garlic", "shellfish", "high_protein|high_fiber|heart_healthy|mediterranean", 25, 350, "general", 4, "Superfood twist on Egyptian seafood"],
    ["LU_007", "شوربة سي فود مخلية (بدون كريمة)", "Clear Seafood Soup (No Cream)", "lunch", 250, 30, 10, 6, 2, "shrimp|calamari|white_fish|celery|carrot|onion|lemon", "fish|shellfish", "low_fat|low_carb|high_protein|diabetic_friendly", 25, 400, "alexandrian", 4, "Diet friendly seafood soup"],
    ["LU_008", "سمك دنيس مشوي مع خضار سوتيه", "Grilled Sea Bass with Sauteed Veggies", "lunch", 330, 34, 15, 10, 5, "sea_bass|zucchini|carrot|green_beans|lemon", "fish", "low_carb|high_protein|heart_healthy|mediterranean", 30, 350, "general", 4, "Premium healthy fish option"],
    ["LU_009", "سلطة تونة بالبصل والفلفل والليمون", "Tuna Salad with Onion and Bell Pepper", "lunch", 290, 28, 12, 10, 4, "canned_tuna|onion|bell_pepper|tomato|lemon|olive_oil", "fish", "low_carb|high_protein|omega3", 10, 300, "general", 5, "Water-packed tuna"],
    ["LU_010", "مكرونة قمح كامل بالتونة والصلصة الحمراء", "Whole Wheat Pasta with Tuna and Red Sauce", "lunch", 420, 32, 45, 11, 8, "whole_wheat_pasta|canned_tuna|tomato_sauce|onion|garlic", "fish|gluten", "high_protein|high_fiber|mediterranean", 20, 350, "general", 4, "Complex carbs and lean protein"],
    ["LU_011", "سمك فيليه مشوي بالليمون والكزبرة", "Grilled Fish Fillet with Lemon & Coriander", "lunch", 260, 30, 5, 8, 1, "white_fish_fillet|lemon|coriander|garlic|olive_oil", "fish", "low_fat|low_carb|high_protein|diabetic_friendly", 20, 200, "general", 5, "Very light and digestible"],
    ["LU_012", "طاجن سمك صيادية في الفرن (زيت قليل)", "Oven Baked Sayadeya Fish Tagine", "lunch", 380, 32, 35, 10, 4, "white_fish|rice|tomato|onion|cumin|garlic", "fish", "high_protein", 45, 350, "general", 4, "Traditional but reduced oil"],
    ["LU_013", "أرز بالجمبري دايت مع سلطة", "Light Shrimp Rice with Salad", "lunch", 410, 25, 50, 8, 5, "shrimp|rice|onion|tomato|green_salad", "shellfish", "high_protein", 35, 350, "alexandrian", 4, "Portion controlled rice"],
    ["LU_014", "ملوخية بالجمبري (طشة بزيت قليل)", "Shrimp Molokhia (Light Garlic Sauce)", "lunch", 320, 28, 15, 12, 6, "molokhia|shrimp|garlic|coriander|olive_oil", "shellfish", "low_carb|high_protein", 30, 350, "alexandrian", 4, "Light tasha"],
    ["LU_015", "كفتة سمك مشوية في الفرن", "Baked Fish Kofta", "lunch", 310, 28, 18, 9, 3, "white_fish|potato|dill|garlic|cumin", "fish", "high_protein|low_fat", 35, 250, "delta", 3, "Healthy alternative to fried"],

    # Chicken (16-30)
    ["LU_016", "صدور دجاج مشوية مع خضار سوتيه", "Grilled Chicken Breast with Sauteed Veggies", "lunch", 350, 40, 15, 10, 6, "chicken_breast|zucchini|carrot|broccoli|olive_oil|herbs", "", "low_carb|high_protein|diabetic_friendly|heart_healthy|mediterranean", 25, 350, "general", 5, "Diet staple"],
    ["LU_017", "شيش طاووق مشوي مع ٣ ملاعق أرز بسمتي", "Grilled Shish Tawook with Basmati Rice", "lunch", 420, 38, 35, 12, 4, "chicken_thighs|basmati_rice|yogurt|bell_pepper|onion|garlic", "dairy", "high_protein", 30, 350, "general", 5, "Skinless chicken thighs"],
    ["LU_018", "نصف دجاجة مسلوقة ومحمرة في الفرن", "Oven-Roasted Half Chicken (Boiled first)", "lunch", 390, 45, 0, 18, 0, "half_chicken|onion|cardamom|bay_leaf", "", "low_carb|high_protein|keto", 60, 300, "general", 5, "Skinless, typical home style"],
    ["LU_019", "دجاج بانيه دايت (في الفرن بدون زيت)", "Oven Baked Chicken Pane", "lunch", 360, 35, 25, 10, 3, "chicken_breast|oat_bran|egg|onion_powder|garlic_powder", "gluten|egg", "high_protein", 30, 250, "general", 5, "Coated with oats/bran and baked"],
    ["LU_020", "شاورما دجاج صحية بخبز الشوفان", "Healthy Chicken Shawarma in Oat Bread", "lunch", 380, 35, 30, 12, 6, "chicken_breast|oat_bread|yogurt|garlic|lemon|vinegar", "dairy|gluten", "high_protein|high_fiber", 25, 300, "general", 5, "Light garlic sauce (thoumaya)"],
    ["LU_021", "ملوخية دايت مع صدر دجاج وأرز مسلوق", "Light Molokhia with Chicken & Boiled Rice", "lunch", 430, 38, 45, 8, 4, "molokhia|chicken_breast|rice|garlic|coriander|broth", "", "high_protein", 40, 450, "general", 5, "Boiled rice, zero oil tasha"],
    ["LU_022", "كفتة دجاج مشوية مع سلطة خضراء", "Grilled Chicken Kofta with Green Salad", "lunch", 310, 32, 10, 12, 4, "minced_chicken|onion|parsley|spices|green_salad", "", "low_carb|high_protein|diabetic_friendly", 25, 300, "general", 4, "Lean chicken breast kofta"],
    ["LU_023", "طاجن فريك بالدجاج في الفرن", "Chicken Freekeh Tagine", "lunch", 440, 35, 50, 9, 8, "freekeh|chicken_pieces|onion|tomato|broth", "gluten", "high_protein|high_fiber|diabetic_friendly", 50, 350, "saidi", 4, "Freekeh is a healthy whole grain"],
    ["LU_024", "صينية بطاطس بالفراخ في الفرن (دايت)", "Oven Chicken and Potato Tray (Diet)", "lunch", 390, 35, 40, 10, 5, "chicken_pieces|potato|tomato_sauce|onion|garlic", "", "high_protein", 60, 400, "general", 5, "No added ghee"],
    ["LU_025", "كبدة دجاج اسكندراني بملعقة زيت واحدة", "Alexandrian Chicken Liver (1 spoon oil)", "lunch", 340, 28, 12, 15, 3, "chicken_liver|green_pepper|garlic|lemon|cumin|olive_oil", "", "low_carb|high_protein|keto", 15, 250, "general", 4, "High iron"],
    ["LU_026", "دجاج مشوي بالزعتر والليمون مع خضار", "Lemon Thyme Grilled Chicken with Veggies", "lunch", 330, 38, 15, 11, 5, "chicken_breast|zucchini|carrot|lemon|thyme|olive_oil", "", "low_carb|high_protein|heart_healthy|mediterranean", 25, 350, "general", 5, "Mediterranean style"],
    ["LU_027", "حواوشي دجاج بخبز بلدي أسمر (في الفرن)", "Chicken Hawawshi in Brown Baladi Bread", "lunch", 380, 30, 45, 9, 7, "minced_chicken|baladi_bread|onion|bell_pepper|spices", "gluten", "high_protein", 30, 250, "general", 4, "Baked without extra fat"],
    ["LU_028", "نجريسكو بالفراخ (دايت بصلصة بيضاء خفيفة)", "Light Chicken Negresco", "lunch", 430, 32, 45, 12, 4, "pasta|chicken_breast|mushroom|skim_milk|bell_pepper", "gluten|dairy", "high_protein", 60, 300, "general", 5, "Chicken and mushroom pasta bake"],
    ["LU_029", "سلطة دجاج مشوي مع خس وطماطم وخيار", "Grilled Chicken Salad", "lunch", 270, 35, 10, 8, 5, "chicken_breast|lettuce|tomato|cucumber|lemon|olive_oil", "", "low_carb|high_protein|keto|diabetic_friendly", 15, 350, "general", 5, "Dressing on the side"],
    ["LU_030", "طاجن لسان عصفور بالدجاج دايت", "Orzo Pasta Tagine with Chicken", "lunch", 410, 32, 45, 9, 3, "orzo_pasta|chicken_pieces|tomato_sauce|onion|broth", "gluten", "high_protein", 40, 350, "general", 4, "Lightened up traditional dish"],

    # Lean Meat (Beef/Veal/Lamb) (31-45)
    ["LU_031", "كفتة لحم مشوية (قليلة الدسم) مع سلطة", "Grilled Lean Meat Kofta with Salad", "lunch", 350, 30, 10, 18, 4, "lean_minced_meat|onion|parsley|spices|green_salad", "", "low_carb|high_protein|diabetic_friendly", 25, 300, "general", 5, "90% lean meat"],
    ["LU_032", "كباب حلة دايت (بدون سمن) مع أرز أبيض", "Light Kebab Halla with White Rice", "lunch", 420, 35, 45, 12, 3, "lean_beef_cubes|onion|garlic|rice|spices", "", "high_protein", 60, 350, "general", 5, "Cooked in own juices/onion"],
    ["LU_033", "طاجن بامية باللحم الموزة دايت", "Light Okra Tagine with Veal", "lunch", 380, 32, 25, 14, 8, "okra|veal|tomato_sauce|onion|garlic", "", "low_carb|high_protein|high_fiber|diabetic_friendly", 60, 400, "upper_egypt", 5, "Veal is lean, no added ghee"],
    ["LU_034", "كبدة اسكندراني مشوية مع نصف رغيف بلدي", "Grilled Alexandrian Liver with Half Baladi Loaf", "lunch", 390, 30, 35, 12, 5, "beef_liver|garlic|green_pepper|lemon|cumin|baladi_bread", "gluten", "high_protein", 15, 300, "alexandrian", 5, "Minimal oil, high iron"],
    ["LU_035", "طاجن تورلي باللحم المفروم اللايت", "Mixed Veggie Tagine with Lean Minced Meat", "lunch", 330, 25, 30, 12, 8, "zucchini|carrot|potato|peas|lean_minced_meat|tomato_sauce", "", "high_protein|high_fiber|diabetic_friendly", 50, 400, "general", 4, "Nutrient dense"],
    ["LU_036", "فاصوليا خضراء باللحم مع ٣ ملاعق أرز", "Green Beans with Beef and 3 tbs Rice", "lunch", 380, 32, 35, 10, 7, "green_beans|lean_beef|tomato_sauce|onion|rice", "", "high_protein|high_fiber", 45, 350, "general", 5, "Staple homemade lunch"],
    ["LU_037", "سبانخ باللحم المفروم وحمص الطبيخ", "Spinach with Minced Meat and Chickpeas", "lunch", 320, 26, 25, 12, 9, "spinach|lean_minced_meat|chickpeas|tomato_sauce|onion", "", "low_carb|high_protein|high_fiber|diabetic_friendly", 40, 350, "general", 5, "Iron & Fiber rich"],
    ["LU_038", "كفتة داوود باشا دايت (في الفرن)", "Light Dawood Basha Kofta (Oven Baked)", "lunch", 370, 28, 25, 15, 5, "lean_minced_meat|tomato_sauce|onion|garlic|rice", "", "high_protein", 40, 350, "general", 4, "Kofta is baked, not fried"],
    ["LU_039", "شاورما لحم صحية بخبز أسمر", "Healthy Beef Shawarma in Brown Bread", "lunch", 410, 30, 40, 14, 6, "lean_beef|onion|parsley|tomato|tahini|brown_bread", "gluten|sesame", "high_protein", 25, 300, "general", 5, "Light tahini sauce"],
    ["LU_040", "صينية كوسة باللحمة المفرومة في الفرن", "Baked Zucchini with Minced Meat", "lunch", 310, 25, 20, 12, 6, "zucchini|lean_minced_meat|tomato_sauce|onion", "", "low_carb|high_protein|diabetic_friendly", 45, 350, "general", 4, "No bechamel, just tomato sauce"],
    ["LU_041", "كباب مشوي مع خضار مشوي", "Grilled Beef Kebab with Grilled Veggies", "lunch", 360, 38, 15, 14, 5, "lean_beef_cubes|onion|tomato|bell_pepper|spices", "", "low_carb|high_protein|keto|diabetic_friendly", 30, 350, "general", 5, "Pure lean protein"],
    ["LU_042", "بسلة بالجزر واللحمة مع أرز أبيض", "Peas & Carrots with Beef and White Rice", "lunch", 440, 32, 50, 11, 8, "peas|carrot|lean_beef|tomato_sauce|rice", "", "high_protein", 50, 400, "general", 5, "Controlled rice portion"],
    ["LU_043", "طاجن لسان عصفور باللحم الموزة", "Orzo Tagine with Veal", "lunch", 430, 34, 45, 12, 3, "orzo_pasta|veal|tomato_sauce|onion|broth", "gluten", "high_protein", 45, 350, "general", 4, "Comfort food"],
    ["LU_044", "لحمة مسلوقة ومحمرة في الفرن مع شوربة", "Boiled Oven-Roasted Beef with Broth", "lunch", 340, 35, 5, 18, 1, "beef|onion|cardamom|broth", "", "low_carb|high_protein|keto", 60, 250, "general", 5, "Classic simple preparation"],
    ["LU_045", "رقاق باللحمة المفرومة (دايت في الفرن)", "Light Baked Roqaq with Minced Meat", "lunch", 410, 25, 45, 12, 3, "roqaq_pastry|lean_minced_meat|broth|onion", "gluten", "high_protein", 35, 250, "general", 4, "Brushed with broth instead of ghee"],

    # Stuffed Veggies (Mahshi) & Koshari & Legumes (46-60)
    ["LU_046", "محشي كرنب دايت (لحم مفروم وخضرة وأرز قليل)", "Healthy Stuffed Cabbage (More meat/greens, less rice)", "lunch", 350, 20, 45, 8, 8, "cabbage|lean_minced_meat|rice|parsley|dill|coriander|tomato_sauce", "", "high_fiber", 60, 350, "general", 5, "Diet modified recipe"],
    ["LU_047", "محشي ورق عنب دايت", "Healthy Stuffed Grape Leaves", "lunch", 370, 18, 50, 10, 9, "grape_leaves|lean_minced_meat|rice|parsley|dill|tomato_sauce", "", "high_fiber", 60, 300, "general", 5, "Diet modified recipe"],
    ["LU_048", "محشي كوسة وباذنجان دايت", "Healthy Stuffed Zucchini and Eggplant", "lunch", 320, 18, 40, 8, 9, "zucchini|eggplant|lean_minced_meat|rice|herbs|tomato_sauce", "", "high_fiber|diabetic_friendly", 50, 400, "general", 5, "Diet modified recipe"],
    ["LU_049", "كشري مصري صحي (عدس وحمص أكثر، مكرونة أقل)", "Healthy Koshari (High Lentil/Chickpea, Low Pasta)", "lunch", 450, 22, 65, 8, 12, "lentils|chickpeas|rice|pasta|tomato_sauce|onion|garlic", "gluten", "vegan|vegetarian|high_protein|high_fiber", 45, 400, "general", 5, "Air-fried onions, protein optimized"],
    ["LU_050", "كشري إسكندراني (عدس أصفر) مع بيض مسلوق", "Alexandrian Koshari (Yellow Lentil) with Boiled Egg", "lunch", 430, 20, 55, 12, 6, "yellow_lentil|rice|boiled_egg|onion|tomato_sauce", "egg", "vegetarian|high_protein", 30, 350, "alexandrian", 5, "Protein from egg and lentils"],
    ["LU_051", "عدس بجبه (بني) مطبوخ مع نصف رغيف", "Cooked Brown Lentils with Half Loaf", "lunch", 380, 22, 60, 5, 14, "brown_lentils|onion|garlic|tomato_sauce|baladi_bread", "gluten", "vegan|vegetarian|high_protein|high_fiber|diabetic_friendly", 40, 400, "general", 4, "High fiber comfort food"],
    ["LU_052", "فاصوليا بيضاء بالصلصة مع أرز أبيض", "White Beans in Tomato Sauce with Rice", "lunch", 410, 18, 65, 6, 12, "white_beans|tomato_sauce|onion|garlic|rice", "", "vegan|vegetarian|high_fiber", 45, 400, "general", 4, "Plant based protein"],
    ["LU_053", "لوبيا بالصلصة مع أرز أبيض", "Black-eyed Peas in Tomato Sauce with Rice", "lunch", 400, 18, 62, 6, 11, "black_eyed_peas|tomato_sauce|onion|garlic|rice", "", "vegan|vegetarian|high_fiber", 45, 400, "general", 4, "Plant based protein"],
    ["LU_054", "طاجن فول بالبيض في الفرن", "Baked Foul Tagine with Eggs", "lunch", 360, 24, 35, 14, 10, "foul|egg|tomato|onion|bell_pepper|cumin", "egg", "vegetarian|high_protein|high_fiber", 25, 300, "general", 4, "Filling meatless lunch"],
    ["LU_055", "بصارة مصرية دايت (بدون طشة مقلية) مع خبز", "Light Bissara with Bread", "lunch", 340, 20, 55, 4, 12, "fava_beans|parsley|dill|coriander|onion|garlic|baladi_bread", "gluten", "vegan|vegetarian|high_fiber", 40, 350, "general", 3, "No fried onions on top"],
    ["LU_056", "قرنبيط مطبوخ بالصلصة (بدون قلي) مع لحم مفروم", "Cooked Cauliflower in Tomato Sauce with Minced Meat", "lunch", 310, 22, 20, 14, 7, "cauliflower|lean_minced_meat|tomato_sauce|onion|garlic", "", "low_carb|high_protein|diabetic_friendly", 35, 350, "general", 4, "Oven baked/stewed instead of fried"],
    ["LU_057", "مسقعة دايت (باذنجان مشوي) باللحمة المفرومة", "Light Moussaka (Grilled Eggplant) with Minced Meat", "lunch", 330, 24, 25, 12, 8, "eggplant|bell_pepper|lean_minced_meat|tomato_sauce|onion|garlic", "", "low_carb|high_protein|high_fiber|diabetic_friendly", 45, 350, "general", 5, "Eggplant baked/air-fried"],
    ["LU_058", "محشي بصل وطماطم دايت", "Healthy Stuffed Onions and Tomatoes", "lunch", 280, 15, 40, 6, 7, "onion|tomato|lean_minced_meat|rice|herbs", "", "high_fiber", 50, 300, "general", 3, "Lower carb than other mahshi"],
    ["LU_059", "فريك مفلفل بالكبد والقوانص", "Fluffy Freekeh with Chicken Liver and Giblets", "lunch", 420, 28, 48, 12, 7, "freekeh|chicken_liver|chicken_giblets|onion|spices", "gluten", "high_protein|high_fiber", 40, 300, "general", 4, "Traditional rural dish"],
    ["LU_060", "أرنب محمر في الفرن مع ملوخية", "Oven Roasted Rabbit with Molokhia", "lunch", 340, 38, 15, 12, 3, "rabbit|molokhia|garlic|coriander|broth", "", "low_carb|high_protein", 50, 350, "general", 4, "Rabbit is very lean"],

    # Pasta, Misc & Salads (61-75)
    ["LU_061", "مكرونة بشاميل دايت (لبن خالي الدسم، لحم صافي)", "Light Macaroni Bechamel", "lunch", 420, 28, 45, 12, 4, "pasta|lean_minced_meat|skim_milk|whole_wheat_flour|onion", "gluten|dairy", "high_protein", 60, 300, "general", 5, "Diet friendly portion and prep"],
    ["LU_062", "مكرونة بالصلصة الحمراء وكبدة اسكندراني", "Pasta with Red Sauce and Alexandrian Liver", "lunch", 460, 28, 55, 14, 5, "pasta|tomato_sauce|beef_liver|garlic|green_pepper", "gluten", "high_protein", 30, 350, "alexandrian", 5, "Street food made healthy"],
    ["LU_063", "سلطة حمص الشام بالخضار والليمون", "Chickpea Veggie Salad with Lemon", "lunch", 290, 14, 45, 6, 12, "chickpeas|tomato|cucumber|onion|parsley|lemon|cumin", "", "vegan|vegetarian|high_fiber|high_protein|mediterranean", 10, 350, "general", 4, "Very filling plant protein"],
    ["LU_064", "طاجن مكرونة بالفراخ في الفرن (زي محلات الكشري)", "Oven Baked Chicken Pasta Tagine", "lunch", 410, 30, 50, 10, 4, "pasta|chicken_pieces|tomato_sauce|onion|garlic", "gluten", "high_protein", 45, 350, "general", 5, "Healthy version of street food"],
    ["LU_065", "شريحة ديك رومي مشوي مع خضار مشوي", "Grilled Turkey Breast with Grilled Veggies", "lunch", 310, 42, 15, 8, 5, "turkey_breast|zucchini|bell_pepper|onion|spices", "", "low_carb|high_protein|diabetic_friendly", 30, 350, "general", 4, "Ultra lean protein"],
    ["LU_066", "بطاطس محشية لحمة مفرومة في الفرن", "Stuffed Potatoes with Minced Meat", "lunch", 360, 24, 40, 10, 6, "potato|lean_minced_meat|tomato_sauce|onion", "", "high_protein", 50, 350, "general", 4, "Comforting and filling"],
    ["LU_067", "خرشوف محشي لحمة مفرومة دايت", "Stuffed Artichokes with Lean Meat", "lunch", 280, 26, 22, 8, 10, "artichoke|lean_minced_meat|tomato_sauce|onion|parsley", "", "low_carb|high_protein|high_fiber|diabetic_friendly", 45, 300, "general", 4, "Liver-friendly, low cal"],
    ["LU_068", "سلطة كينوا بالخضار والجبنة الفيتا", "Quinoa Salad with Veggies and Feta", "lunch", 320, 12, 40, 12, 8, "quinoa|cucumber|tomato|parsley|light_feta|lemon|olive_oil", "dairy", "vegetarian|high_fiber|mediterranean", 15, 300, "general", 3, "Modern healthy lunch"],
    ["LU_069", "شاورما فطر (مشروم) بخبز أسمر", "Mushroom Shawarma in Brown Bread", "lunch", 280, 12, 38, 9, 7, "mushroom|onion|bell_pepper|vinegar|spices|brown_bread", "gluten", "vegan|vegetarian|high_fiber", 20, 250, "general", 3, "Vegan alternative"],
    ["LU_070", "طاجن عكاوي دايت (لحم بقري خالي الدسم)", "Light Oxtail Tagine (Lean Beef)", "lunch", 420, 38, 10, 24, 2, "lean_beef|onion|tomato|nutmeg|cardamom", "", "low_carb|high_protein|keto", 120, 300, "general", 4, "Traditional dish made with lean cuts"],
    ["LU_071", "دجاج مشوي على الفحم (ربع دجاجة) مع سلطة", "Charcoal Grilled Chicken (Quarter) with Salad", "lunch", 290, 32, 8, 14, 3, "chicken_quarter|green_salad|lemon|spices", "", "low_carb|high_protein|keto|diabetic_friendly", 40, 300, "general", 5, "Skin removed"],
    ["LU_072", "ساندوتش كبدة وردة (مشوية) في عيش أسمر", "Grilled Bran-Coated Liver in Brown Bread", "lunch", 380, 28, 45, 10, 6, "beef_liver|wheat_bran|brown_bread|garlic|cumin", "gluten", "high_protein", 20, 250, "general", 4, "Healthy alternative to deep fried"],
    ["LU_073", "طاجن فول حراتي بالكزبرة (بدون لحم)", "Green Fava Bean Tagine with Coriander", "lunch", 310, 18, 45, 6, 12, "green_fava_beans|tomato_sauce|coriander|garlic|onion", "", "vegan|vegetarian|high_fiber", 35, 350, "delta", 3, "Seasonal vegetable tagine"],
    ["LU_074", "كفتة عدس (نباتي) في الفرن مع سلطة", "Baked Lentil Kofta (Vegan) with Salad", "lunch", 340, 18, 50, 8, 14, "brown_lentils|bulgur|onion|parsley|cumin|green_salad", "gluten", "vegan|vegetarian|high_fiber|high_protein", 35, 300, "general", 3, "Economical and healthy"],
    ["LU_075", "سمك سلمون مشوي بالفرن مع بطاطس مهروسة", "Baked Salmon with Mashed Potatoes", "lunch", 460, 34, 30, 22, 4, "salmon|potato|lemon|garlic|olive_oil|dill", "fish", "high_protein|omega3|heart_healthy|mediterranean", 30, 350, "general", 3, "High in Omega-3 fats"]
]

def append_to_csv():
    file_path = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'meals.csv')
    
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    file_exists = os.path.exists(file_path)
    
    with open(file_path, 'a', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        if not file_exists:
            writer.writerow(['id', 'name_ar', 'name_en', 'category', 'calories', 'protein_g', 'carbs_g', 'fat_g', 'fiber_g', 'ingredients', 'allergens', 'diet_tags', 'prep_time_min', 'portion_size_g', 'region', 'popularity', 'source_notes'])
            
        for meal in LUNCHES:
            writer.writerow(meal)
            
    print(f"Successfully appended {len(LUNCHES)} lunch meals to {file_path}")

if __name__ == '__main__':
    append_to_csv()
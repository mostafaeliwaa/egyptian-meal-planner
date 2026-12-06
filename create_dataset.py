"""
Egyptian Meal Dataset Generator
Creates a comprehensive dataset of Egyptian meals with calorie information
for fine-tuning FLAN-T5-base model.
"""

import json
import random
import csv
import os

# ============================================================
# Egyptian Meals Database with Calories (per serving)
# ============================================================

EGYPTIAN_MEALS = {
    "breakfast": [
        {"name": "فول مدمس بزيت الزيتون والليمون", "name_en": "Foul Medames with olive oil & lemon", "calories": 280, "protein": 15, "carbs": 38, "fat": 8},
        {"name": "جبنة قريش بالطماطم والخيار", "name_en": "Cottage Cheese with tomatoes & cucumber", "calories": 150, "protein": 18, "carbs": 8, "fat": 4},
        {"name": "بيض مسلوق مع دقة ورغيف سن", "name_en": "Boiled Eggs with Dukkah & bran bread", "calories": 250, "protein": 16, "carbs": 20, "fat": 11},
        {"name": "شكشوكة صحية (بيض بالخضار والطماطم)", "name_en": "Healthy Shakshuka", "calories": 220, "protein": 14, "carbs": 12, "fat": 12},
        {"name": "بليلة باللبن خالي الدسم بدون سكر", "name_en": "Belila with skim milk", "calories": 200, "protein": 10, "carbs": 35, "fat": 2},
        {"name": "شوفان بالتمر واللبن", "name_en": "Oatmeal with dates and milk", "calories": 260, "protein": 12, "carbs": 45, "fat": 4},
        {"name": "فول نابت (بدون زيت)", "name_en": "Sprouted Foul (Foul Nabet)", "calories": 180, "protein": 14, "carbs": 28, "fat": 2},
        {"name": "طعمية في الفرن (صحية)", "name_en": "Baked Ta'ameya (Healthy Falafel)", "calories": 200, "protein": 10, "carbs": 25, "fat": 6},
        {"name": "أومليت بالسبانخ والمشروم", "name_en": "Spinach & Mushroom Omelette", "calories": 210, "protein": 16, "carbs": 5, "fat": 14},
        {"name": "زبادي يوناني أو بلدي مع عسل نحل", "name_en": "Baladi Yogurt with Honey", "calories": 140, "protein": 9, "carbs": 18, "fat": 4},
        {"name": "فول بالطحينة والخيار", "name_en": "Foul with tahini and cucumber", "calories": 300, "protein": 16, "carbs": 35, "fat": 12},
        {"name": "فول بالبسطرمة (بدون دهون إضافية)", "name_en": "Foul with lean pastrami", "calories": 320, "protein": 22, "carbs": 35, "fat": 10},
        {"name": "فول بالزيت الحار (زيت بذر الكتان)", "name_en": "Foul with flaxseed oil", "calories": 290, "protein": 15, "carbs": 38, "fat": 10},
        {"name": "بطاطس بيوريه مسلوقة بالبقدونس والثوم", "name_en": "Mashed boiled potato with parsley", "calories": 180, "protein": 4, "carbs": 35, "fat": 2},
        {"name": "عيش بلدي مع جبنة بيضاء لايت وخيار", "name_en": "Baladi bread with light cheese", "calories": 220, "protein": 12, "carbs": 30, "fat": 5},
        {"name": "عيش بلدي مع لبنة وزعتر", "name_en": "Baladi bread with Labneh & zaatar", "calories": 240, "protein": 10, "carbs": 30, "fat": 8},
        {"name": "عجة في الفرن (بدون قلي)", "name_en": "Baked Eggah", "calories": 230, "protein": 16, "carbs": 10, "fat": 14},
        {"name": "بيضتين مسلوقين مع جرجير ونصف رغيف", "name_en": "Boiled eggs with arugula", "calories": 260, "protein": 18, "carbs": 25, "fat": 12},
        {"name": "جبنة قريش بالفلفل الألوان وزيت الزيتون", "name_en": "Cottage cheese with bell peppers", "calories": 170, "protein": 18, "carbs": 10, "fat": 7},
        {"name": "مش دايت (جبنة قريش بالطماطم والبصل)", "name_en": "Light Mish with veggies", "calories": 160, "protein": 18, "carbs": 12, "fat": 5},
        {"name": "جبنة حلوم مشوية مع طماطم", "name_en": "Grilled Halloumi with tomatoes", "calories": 280, "protein": 16, "carbs": 5, "fat": 20},
        {"name": "فول اسكندراني بالبصل والطماطم", "name_en": "Alexandrian Foul (veggies)", "calories": 250, "protein": 15, "carbs": 40, "fat": 4},
        {"name": "أومليت بياض البيض مع المشروم", "name_en": "Egg whites omelette with mushrooms", "calories": 120, "protein": 20, "carbs": 4, "fat": 2},
        {"name": "عيش تورتيلا أسمر مع جبنة لايت وخيار", "name_en": "Whole wheat wrap with light cheese", "calories": 200, "protein": 10, "carbs": 28, "fat": 5},
        {"name": "بليلة باللوز والقرفة", "name_en": "Belila with almonds and cinnamon", "calories": 250, "protein": 12, "carbs": 35, "fat": 8},
        {"name": "شوفان بالموز المهروس واللبن", "name_en": "Oats with banana and milk", "calories": 300, "protein": 12, "carbs": 55, "fat": 4},
        {"name": "شريحة جبنة رومي لايت مع عيش بلدي", "name_en": "Light Roomi cheese with baladi bread", "calories": 260, "protein": 14, "carbs": 30, "fat": 10},
        {"name": "فول بالكمون والليمون مع سلطة خضراء", "name_en": "Foul with cumin and green salad", "calories": 260, "protein": 15, "carbs": 42, "fat": 4},
        {"name": "جبنة فيتا لايت مع زيتون وطماطم", "name_en": "Light Feta with olives and tomatoes", "calories": 190, "protein": 10, "carbs": 8, "fat": 12},
        {"name": "بطاطا حلوة مهروسة برشة قرفة", "name_en": "Mashed sweet potato with cinnamon", "calories": 160, "protein": 3, "carbs": 35, "fat": 1},
        {"name": "كوسة بالبيض (بدون زيت كتير)", "name_en": "Zucchini and egg scramble", "calories": 190, "protein": 14, "carbs": 8, "fat": 10},
        {"name": "عيش بلدي مع زبدة فول سوداني طبيعية", "name_en": "Baladi bread with natural peanut butter", "calories": 320, "protein": 14, "carbs": 35, "fat": 16},
        {"name": "توست أسمر مع أفوكادو مهروس", "name_en": "Brown toast with mashed avocado", "calories": 240, "protein": 6, "carbs": 25, "fat": 14},
        {"name": "بيض مسلوق مع شرائح طماطم وكمون", "name_en": "Boiled eggs with tomato slices", "calories": 160, "protein": 12, "carbs": 4, "fat": 10},
        {"name": "جبنة قريش بالنعناع وزيت الزيتون", "name_en": "Cottage cheese with mint and olive oil", "calories": 180, "protein": 18, "carbs": 6, "fat": 9},
    ],
    "lunch": [
        {"name": "سمك بلطي مشوي مع سلطة خضراء", "name_en": "Grilled Tilapia with green salad", "calories": 320, "protein": 35, "carbs": 10, "fat": 8},
        {"name": "صدور دجاج مشوية مع خضار سوتيه", "name_en": "Grilled Chicken Breast with veggies", "calories": 350, "protein": 40, "carbs": 15, "fat": 10},
        {"name": "ملوخية (بدون طشة سمن) مع دجاج مسلوق", "name_en": "Light Molokhia with boiled chicken", "calories": 380, "protein": 32, "carbs": 20, "fat": 12},
        {"name": "شوربة عدس أصفر مع توست أسمر", "name_en": "Lentil Soup with brown toast", "calories": 300, "protein": 18, "carbs": 45, "fat": 4},
        {"name": "بامية دايت بقطع اللحم الصافي", "name_en": "Light Okra with lean meat", "calories": 340, "protein": 28, "carbs": 25, "fat": 12},
        {"name": "كشري مصري دايت (مكرونة قليلة وعدس أكثر)", "name_en": "Healthy Koshari (High lentil)", "calories": 420, "protein": 20, "carbs": 65, "fat": 8},
        {"name": "طاجن تورلي خضار في الفرن (بدون دهون)", "name_en": "Baked Mixed Veggies (Tourly)", "calories": 250, "protein": 8, "carbs": 35, "fat": 5},
        {"name": "سلطة تونة بالخضار والليمون", "name_en": "Tuna Salad with lemon", "calories": 280, "protein": 30, "carbs": 12, "fat": 10},
        {"name": "كفتة مشوية في الفرن (لحم قليل الدسم)", "name_en": "Lean Grilled Kofta", "calories": 350, "protein": 32, "carbs": 8, "fat": 18},
        {"name": "فاصوليا خضراء بالصلصة مع أرز مسلوق", "name_en": "Green Beans with boiled rice", "calories": 320, "protein": 12, "carbs": 55, "fat": 4},
        {"name": "محشي ورق عنب دايت (لحم مفروم وخضار أكثر)", "name_en": "Healthy Stuffed Grape Leaves", "calories": 350, "protein": 18, "carbs": 45, "fat": 10},
        {"name": "سمك ماكريل مشوي في الفرن", "name_en": "Baked Mackerel Fish", "calories": 400, "protein": 32, "carbs": 5, "fat": 24},
        {"name": "شيش طاووق مشوي مع أرز بني", "name_en": "Grilled Shish Tawook with brown rice", "calories": 450, "protein": 38, "carbs": 45, "fat": 14},
        {"name": "سمك صيادية مع أرز بني (قليل الزيت)", "name_en": "Fish Sayadeya with brown rice", "calories": 420, "protein": 30, "carbs": 50, "fat": 10},
        {"name": "مكرونة بشاميل دايت (لبن خالي ولحم صافي)", "name_en": "Light Macaroni Béchamel", "calories": 400, "protein": 28, "carbs": 45, "fat": 12},
        {"name": "فاصوليا بيضاء بصلصة خفيفة مع دجاج", "name_en": "White beans in light sauce with chicken", "calories": 380, "protein": 32, "carbs": 45, "fat": 8},
        {"name": "لوبيا بصلصة خفيفة مع لحم أحمر", "name_en": "Black-eyed peas with lean beef", "calories": 390, "protein": 30, "carbs": 42, "fat": 10},
        {"name": "قرنبيط في الفرن مع جبنة لايت", "name_en": "Baked Cauliflower with light cheese", "calories": 220, "protein": 14, "carbs": 18, "fat": 10},
        {"name": "محشي كوسة وباذنجان دايت (أرز قليل)", "name_en": "Healthy Stuffed Zucchini & Eggplant", "calories": 320, "protein": 15, "carbs": 40, "fat": 8},
        {"name": "سمك سالمون مشوي مع خضار سوتيه", "name_en": "Grilled Salmon with veggies", "calories": 450, "protein": 35, "carbs": 15, "fat": 25},
        {"name": "سبانخ بالحمص واللحم المفروم اللايت", "name_en": "Spinach with chickpeas & lean meat", "calories": 310, "protein": 22, "carbs": 30, "fat": 10},
        {"name": "طبق شاورما دجاج صحية مع ثومية زبادي", "name_en": "Healthy Chicken Shawarma platter", "calories": 380, "protein": 35, "carbs": 25, "fat": 14},
        {"name": "طبق شاورما لحم صافي مع بصل وبقدونس", "name_en": "Lean Meat Shawarma platter", "calories": 400, "protein": 32, "carbs": 20, "fat": 18},
        {"name": "قوارب بطاطس مشوية ومحشية لحم مفروم", "name_en": "Baked potato boats with minced meat", "calories": 350, "protein": 24, "carbs": 40, "fat": 10},
        {"name": "دجاجة كاملة مشوية (بدون جلد) مع خضار", "name_en": "Roasted chicken (no skin) with veggies", "calories": 380, "protein": 42, "carbs": 20, "fat": 12},
        {"name": "كبدة دجاج بالفلفل والبصل (زيت قليل)", "name_en": "Chicken liver with bell peppers", "calories": 320, "protein": 28, "carbs": 15, "fat": 14},
        {"name": "أرانب مسلوقة أو مشوية مع خضار", "name_en": "Rabbit stew with veggies", "calories": 300, "protein": 30, "carbs": 20, "fat": 8},
        {"name": "خرشوف محشي لحم مفروم لايت في الفرن", "name_en": "Stuffed Artichokes with lean meat", "calories": 280, "protein": 25, "carbs": 22, "fat": 10},
        {"name": "مسقعة دايت في الفرن باللحم المفروم", "name_en": "Baked Moussaka with lean meat", "calories": 320, "protein": 22, "carbs": 25, "fat": 12},
        {"name": "جمبري مشوي مع سلطة خضراء وأرز بني", "name_en": "Grilled Shrimp with salad & brown rice", "calories": 350, "protein": 32, "carbs": 40, "fat": 6},
        {"name": "محشي كرنب دايت (أرز قليل وخضرة كتير)", "name_en": "Healthy Stuffed Cabbage", "calories": 330, "protein": 14, "carbs": 45, "fat": 8},
        {"name": "صينية كفتة بالبطاطس والطماطم في الفرن", "name_en": "Baked Kofta with potatoes", "calories": 390, "protein": 28, "carbs": 35, "fat": 14},
        {"name": "سمك دنيس مشوي مع سلطة", "name_en": "Grilled Sea Bass with salad", "calories": 340, "protein": 36, "carbs": 8, "fat": 15},
        {"name": "كشري أصفر (عدس وأرز) مع بيض مسلوق", "name_en": "Yellow Lentil Koshari with boiled eggs", "calories": 450, "protein": 22, "carbs": 55, "fat": 14},
        {"name": "بسلة بالجزر واللحم مع أرز مسلوق", "name_en": "Peas & Carrots with meat and boiled rice", "calories": 400, "protein": 25, "carbs": 50, "fat": 10},
    ],
    "dinner": [
        {"name": "سلطة جبنة قريش بالزعتر وزيت الزيتون", "name_en": "Cottage Cheese Salad with thyme", "calories": 180, "protein": 18, "carbs": 8, "fat": 7},
        {"name": "زبادي بلدي بالخيار والنعناع", "name_en": "Yogurt with cucumber & mint", "calories": 120, "protein": 8, "carbs": 12, "fat": 4},
        {"name": "شوربة خضار فريش", "name_en": "Fresh Vegetable Soup", "calories": 150, "protein": 5, "carbs": 25, "fat": 2},
        {"name": "نصف رغيف بلدي مع بيضة مسلوقة", "name_en": "Half Baladi Bread with boiled egg", "calories": 210, "protein": 10, "carbs": 25, "fat": 6},
        {"name": "شريحة دجاج مشوي مع سلطة خضراء", "name_en": "Grilled Chicken slice with salad", "calories": 250, "protein": 28, "carbs": 10, "fat": 8},
        {"name": "بابا غنوج صحي (بدون طحينة كثيرة)", "name_en": "Light Baba Ghanoush", "calories": 160, "protein": 5, "carbs": 20, "fat": 6},
        {"name": "فول خفيف بالليمون والكمون", "name_en": "Light Foul with cumin", "calories": 200, "protein": 12, "carbs": 30, "fat": 3},
        {"name": "بطاطس مشوية في الفرن مع بهارات", "name_en": "Baked Potato with herbs", "calories": 180, "protein": 4, "carbs": 40, "fat": 1},
        {"name": "بطيخ مع جبنة بيضاء لايت", "name_en": "Watermelon with light white cheese", "calories": 160, "protein": 6, "carbs": 25, "fat": 4},
        {"name": "سلطة تونة بالذرة والفلفل الألوان", "name_en": "Tuna salad with corn and bell peppers", "calories": 220, "protein": 25, "carbs": 15, "fat": 6},
        {"name": "ساندوتش خضار مشوي في عيش بلدي", "name_en": "Grilled veggies wrap in baladi bread", "calories": 200, "protein": 6, "carbs": 35, "fat": 4},
        {"name": "جبنة فيتا لايت مع خيار وطماطم", "name_en": "Light Feta with cucumber & tomatoes", "calories": 150, "protein": 8, "carbs": 10, "fat": 8},
        {"name": "شوربة دجاج بالشعرية (قليلة)", "name_en": "Chicken soup with vermicelli", "calories": 180, "protein": 15, "carbs": 20, "fat": 4},
        {"name": "زبادي يوناني بالفواكه", "name_en": "Greek yogurt with fruits", "calories": 160, "protein": 12, "carbs": 20, "fat": 3},
        {"name": "أومليت بالطماطم والفلفل الأخضر", "name_en": "Omelette with tomatoes & green peppers", "calories": 190, "protein": 14, "carbs": 6, "fat": 12},
        {"name": "بيضتين مسلوقين مع سلطة خضراء", "name_en": "Two boiled eggs with green salad", "calories": 180, "protein": 14, "carbs": 10, "fat": 10},
        {"name": "جبنة قريش بحبة البركة", "name_en": "Cottage cheese with black seeds", "calories": 140, "protein": 16, "carbs": 6, "fat": 5},
        {"name": "فول بزيت الزيتون مع سلطة طماطم", "name_en": "Foul with olive oil & tomato salad", "calories": 240, "protein": 14, "carbs": 30, "fat": 8},
        {"name": "بطاطا حلوة مشوية في الفرن", "name_en": "Roasted sweet potato", "calories": 150, "protein": 3, "carbs": 35, "fat": 0},
        {"name": "ساندوتش طعمية في الفرن مع سلطة كتير", "name_en": "Baked Ta'ameya sandwich with salad", "calories": 250, "protein": 10, "carbs": 35, "fat": 8},
        {"name": "عيش بلدي مع لبنة لايت", "name_en": "Baladi bread with light Labneh", "calories": 200, "protein": 8, "carbs": 30, "fat": 5},
        {"name": "سلطة كينوا بالخيار والطماطم", "name_en": "Quinoa salad with cucumber & tomatoes", "calories": 220, "protein": 8, "carbs": 35, "fat": 6},
        {"name": "بولة شوربة عدس صغيرة بالليمون", "name_en": "Small lentil soup with lemon", "calories": 180, "protein": 12, "carbs": 28, "fat": 2},
        {"name": "بواقي دجاج مشوي مع سلطة خضراء", "name_en": "Leftover grilled chicken with salad", "calories": 200, "protein": 25, "carbs": 10, "fat": 6},
        {"name": "حمص مطحون (ديب) مع شرائح جزر وخيار", "name_en": "Hummus dip with carrot & cucumber", "calories": 180, "protein": 6, "carbs": 20, "fat": 9},
        {"name": "شرائح ديك رومي مدخن مع خس وطماطم", "name_en": "Smoked turkey slices with lettuce", "calories": 120, "protein": 18, "carbs": 5, "fat": 3},
        {"name": "نصف رغيف بلدي مع شريحة رومي لايت", "name_en": "Half baladi bread with light Roomi", "calories": 210, "protein": 10, "carbs": 25, "fat": 7},
        {"name": "شوربة مشروم صحية (بدون كريمة)", "name_en": "Healthy mushroom soup (no cream)", "calories": 130, "protein": 6, "carbs": 15, "fat": 5},
        {"name": "كوسة سوتيه بالثوم والنعناع", "name_en": "Zucchini sautéed with garlic & mint", "calories": 90, "protein": 3, "carbs": 12, "fat": 4},
        {"name": "سلطة بيض مسلوق مع دريسنج زبادي", "name_en": "Egg salad with yogurt dressing", "calories": 200, "protein": 16, "carbs": 8, "fat": 10},
        {"name": "جبنة قريش مبشور عليها جزر", "name_en": "Cottage cheese with grated carrots", "calories": 130, "protein": 14, "carbs": 10, "fat": 3},
        {"name": "شرائح كنتالوب مع قطعة جبنة لايت", "name_en": "Cantaloupe slices with light cheese", "calories": 140, "protein": 6, "carbs": 20, "fat": 4},
        {"name": "فول بالزيت الحار مع جرجير", "name_en": "Foul with flaxseed oil & arugula", "calories": 260, "protein": 15, "carbs": 30, "fat": 10},
        {"name": "فشار هوائي مع تفاحة خضراء", "name_en": "Air-popped popcorn & green apple", "calories": 160, "protein": 4, "carbs": 35, "fat": 2},
        {"name": "زبادي بالشوفان ومعلقة عسل صغيرة", "name_en": "Yogurt with oats and honey", "calories": 220, "protein": 10, "carbs": 35, "fat": 4},
    ],
    "snack": [
        {"name": "ترمس مسلوق بالليمون والكمون", "name_en": "Lupini Beans (Termes)", "calories": 120, "protein": 12, "carbs": 14, "fat": 2},
        {"name": "بطاطا حلوة مشوية (متوسطة)", "name_en": "Baked Sweet Potato", "calories": 140, "protein": 3, "carbs": 32, "fat": 0},
        {"name": "قطعة جبنة بيضاء مع بطيخ", "name_en": "White Cheese with Watermelon", "calories": 160, "protein": 6, "carbs": 18, "fat": 6},
        {"name": "فشار منزلي بنقطة زيت أو هوائي", "name_en": "Air-popped Popcorn", "calories": 100, "protein": 3, "carbs": 18, "fat": 2},
        {"name": "حفنة سوداني أو لوز غير محمص", "name_en": "Handful of raw peanuts/almonds", "calories": 180, "protein": 7, "carbs": 6, "fat": 14},
        {"name": "حمص الشام (حلبسة) شطة وليمون", "name_en": "Hummus drink (Halabessa)", "calories": 150, "protein": 8, "carbs": 22, "fat": 3},
        {"name": "تفاحة خضراء أو برتقالة", "name_en": "Green Apple or Orange", "calories": 80, "protein": 1, "carbs": 20, "fat": 0},
        {"name": "خيارتين وجزرة", "name_en": "Cucumbers and Carrot", "calories": 50, "protein": 1, "carbs": 12, "fat": 0},
        {"name": "حمص محمص بالبهارات", "name_en": "Spiced roasted chickpeas", "calories": 160, "protein": 8, "carbs": 25, "fat": 4},
        {"name": "تمر (بلح فريش) - ٣ حبات", "name_en": "Fresh Dates (3 pieces)", "calories": 120, "protein": 1, "carbs": 30, "fat": 0},
        {"name": "تين برشومي - حبتين", "name_en": "Fresh Figs (2 pieces)", "calories": 100, "protein": 1, "carbs": 25, "fat": 0},
        {"name": "تين شوكي - ٣ حبات", "name_en": "Prickly Pear (3 pieces)", "calories": 120, "protein": 1, "carbs": 28, "fat": 1},
        {"name": "جوافة - ثمرة كبيرة", "name_en": "Guava (1 large)", "calories": 70, "protein": 2, "carbs": 16, "fat": 1},
        {"name": "رمان - كوب", "name_en": "Pomegranate (1 cup)", "calories": 140, "protein": 2, "carbs": 32, "fat": 1},
        {"name": "يوسفي - حبتين", "name_en": "Mandarin Oranges (2 pieces)", "calories": 90, "protein": 1, "carbs": 22, "fat": 0},
        {"name": "كوب عصير قصب صغير (بدون ثلج كتير)", "name_en": "Sugarcane Juice (small)", "calories": 180, "protein": 0, "carbs": 45, "fat": 0},
        {"name": "فراولة - كوب", "name_en": "Strawberries (1 cup)", "calories": 50, "protein": 1, "carbs": 12, "fat": 0},
        {"name": "عنقود عنب صغير", "name_en": "Small bunch of grapes", "calories": 100, "protein": 1, "carbs": 26, "fat": 0},
        {"name": "خوخ أو مشمش", "name_en": "Peach or Apricot", "calories": 60, "protein": 1, "carbs": 14, "fat": 0},
        {"name": "نصف مانجو صغيرة", "name_en": "Half a small mango", "calories": 100, "protein": 1, "carbs": 25, "fat": 0},
        {"name": "حفنة لب سوري محمص", "name_en": "Roasted sunflower seeds", "calories": 170, "protein": 6, "carbs": 6, "fat": 15},
        {"name": "حفنة لب أبيض", "name_en": "Roasted pumpkin seeds", "calories": 160, "protein": 8, "carbs": 4, "fat": 14},
        {"name": "شرائح كنتالوب", "name_en": "Cantaloupe slices", "calories": 60, "protein": 1, "carbs": 14, "fat": 0},
        {"name": "مربعين شوكولاتة دارك", "name_en": "Dark Chocolate (2 squares)", "calories": 110, "protein": 2, "carbs": 10, "fat": 8},
        {"name": "أرز باللبن (بلبن خالي الدسم وسكر قليل)", "name_en": "Light Rice Pudding", "calories": 180, "protein": 6, "carbs": 32, "fat": 2},
        {"name": "مهلبية دايت (بدون سكر)", "name_en": "Light Mahalabiya", "calories": 150, "protein": 6, "carbs": 25, "fat": 2},
        {"name": "تفاحة مشوية بالقرفة", "name_en": "Baked apple with cinnamon", "calories": 90, "protein": 0, "carbs": 22, "fat": 0},
        {"name": "أصابع جزر مع معلقتين حمص", "name_en": "Carrots with hummus", "calories": 120, "protein": 4, "carbs": 15, "fat": 6},
        {"name": "عين جمل - حفنة", "name_en": "Walnuts (handful)", "calories": 190, "protein": 4, "carbs": 4, "fat": 18},
        {"name": "فستق - حفنة", "name_en": "Pistachios (handful)", "calories": 160, "protein": 6, "carbs": 8, "fat": 13},
        {"name": "موزة", "name_en": "Banana", "calories": 105, "protein": 1, "carbs": 27, "fat": 0},
        {"name": "تمر جاف - ٣ حبات", "name_en": "Dried Dates (3 pieces)", "calories": 180, "protein": 2, "carbs": 45, "fat": 0},
        {"name": "كوب زبادي لايت", "name_en": "Light Yogurt Cup", "calories": 80, "protein": 8, "carbs": 10, "fat": 1},
        {"name": "شاي بالنعناع مع معلقة عسل", "name_en": "Mint tea with honey", "calories": 40, "protein": 0, "carbs": 10, "fat": 0},
        {"name": "قطعة كيك شوفان صحي", "name_en": "Healthy oat cake slice", "calories": 180, "protein": 4, "carbs": 25, "fat": 7},
    ]
}

# ============================================================
# Generate training data for FLAN-T5
# ============================================================

def generate_meal_plan(target_calories, tolerance=50):
    """Generate a meal plan that approximates the target calories."""
    
    # Try multiple combinations and pick the best one
    best_plan = None
    best_diff = float('inf')
    
    for _ in range(100):
        plan = {}
        total = 0
        
        # Select breakfast
        breakfast = random.choice(EGYPTIAN_MEALS["breakfast"])
        plan["breakfast"] = breakfast
        total += breakfast["calories"]
        
        # Select lunch
        lunch = random.choice(EGYPTIAN_MEALS["lunch"])
        plan["lunch"] = lunch
        total += lunch["calories"]
        
        # Select dinner
        dinner = random.choice(EGYPTIAN_MEALS["dinner"])
        plan["dinner"] = dinner
        total += dinner["calories"]
        
        # Optionally add a snack
        remaining = target_calories - total
        if remaining > 80:
            suitable_snacks = [s for s in EGYPTIAN_MEALS["snack"] if abs(s["calories"] - remaining) < tolerance * 2]
            if suitable_snacks:
                snack = min(suitable_snacks, key=lambda s: abs(s["calories"] - remaining))
                plan["snack"] = snack
                total += snack["calories"]
            else:
                snack = random.choice(EGYPTIAN_MEALS["snack"])
                plan["snack"] = snack
                total += snack["calories"]
        
        diff = abs(total - target_calories)
        if diff < best_diff:
            best_diff = diff
            best_plan = plan
            best_total = total
    
    return best_plan, best_total


def format_meal_plan(plan, total_calories, target_calories):
    """Format a meal plan into a structured text output."""
    
    output_parts = []
    
    # Breakfast
    b = plan["breakfast"]
    output_parts.append(f"الفطار: {b['name']} ({b['name_en']}) - {b['calories']} سعرة حرارية | بروتين: {b['protein']}جم | كاربس: {b['carbs']}جم | دهون: {b['fat']}جم")
    
    # Lunch
    l = plan["lunch"]
    output_parts.append(f"الغداء: {l['name']} ({l['name_en']}) - {l['calories']} سعرة حرارية | بروتين: {l['protein']}جم | كاربس: {l['carbs']}جم | دهون: {l['fat']}جم")
    
    # Dinner
    d = plan["dinner"]
    output_parts.append(f"العشاء: {d['name']} ({d['name_en']}) - {d['calories']} سعرة حرارية | بروتين: {d['protein']}جم | كاربس: {d['carbs']}جم | دهون: {d['fat']}جم")
    
    # Snack (if exists)
    if "snack" in plan:
        s = plan["snack"]
        output_parts.append(f"سناك: {s['name']} ({s['name_en']}) - {s['calories']} سعرة حرارية | بروتين: {s['protein']}جم | كاربس: {s['carbs']}جم | دهون: {s['fat']}جم")
    
    output_parts.append(f"إجمالي السعرات: {total_calories} سعرة حرارية (الهدف: {target_calories})")
    
    return " | ".join(output_parts)


def create_input_prompt(target_calories):
    """Create varied input prompts for diversity."""
    templates = [
        f"Generate an Egyptian meal plan for {target_calories} calories",
        f"اعمل خطة وجبات مصرية لـ {target_calories} سعرة حرارية",
        f"Create a meal plan with Egyptian food totaling {target_calories} calories",
        f"أنا عايز وجبات مصرية بـ {target_calories} سعرة حرارية",
        f"Plan Egyptian meals for {target_calories} calories per day",
        f"هات وجبات مصري ليوم كامل {target_calories} سعرة حرارية",
        f"Suggest Egyptian dishes for a {target_calories} calorie diet",
        f"اقترح أكل مصري لـ {target_calories} سعرة حرارية",
        f"Egyptian food plan: {target_calories} calories target",
        f"عايز آكل أكل مصري والسعرات تكون {target_calories}",
        f"وجبات مصرية ليوم كامل بإجمالي {target_calories} سعرة",
        f"Design a {target_calories} calorie Egyptian meal plan",
    ]
    return random.choice(templates)


def generate_dataset(num_samples=3000, output_dir="data"):
    """Generate the full training dataset."""
    
    os.makedirs(output_dir, exist_ok=True)
    
    dataset = []
    
    # Target calorie ranges (realistic daily intake values)
    calorie_targets = list(range(1200, 3500, 50))
    
    print(f"Generating {num_samples} training samples...")
    
    for i in range(num_samples):
        target = random.choice(calorie_targets)
        
        plan, total = generate_meal_plan(target)
        
        input_text = create_input_prompt(target)
        output_text = format_meal_plan(plan, total, target)
        
        dataset.append({
            "input": input_text,
            "output": output_text,
            "target_calories": target,
            "actual_calories": total
        })
        
        if (i + 1) % 500 == 0:
            print(f"  Generated {i + 1}/{num_samples} samples")
    
    # Shuffle and split into train/val/test
    random.seed(42)
    random.shuffle(dataset)
    
    train_size = int(0.8 * len(dataset))
    val_size = int(0.1 * len(dataset))
    
    train_data = dataset[:train_size]
    val_data = dataset[train_size:train_size + val_size]
    test_data = dataset[train_size + val_size:]
    
    # Save as JSON
    for name, data in [("train", train_data), ("val", val_data), ("test", test_data)]:
        filepath = os.path.join(output_dir, f"{name}.json")
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Saved {len(data)} samples to {filepath}")
    
    # Also save as CSV for easy viewing
    csv_path = os.path.join(output_dir, "full_dataset.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["input", "output", "target_calories", "actual_calories"])
        writer.writeheader()
        writer.writerows(dataset)
    print(f"Saved full dataset to {csv_path}")
    
    # Save the meals database as reference
    meals_path = os.path.join(output_dir, "egyptian_meals_db.json")
    with open(meals_path, "w", encoding="utf-8") as f:
        json.dump(EGYPTIAN_MEALS, f, ensure_ascii=False, indent=2)
    print(f"Saved meals database to {meals_path}")
    
    # Print statistics
    print("\n=== Dataset Statistics ===")
    print(f"Total samples: {len(dataset)}")
    print(f"Train: {len(train_data)}")
    print(f"Validation: {len(val_data)}")
    print(f"Test: {len(test_data)}")
    print(f"Calorie range: {min(d['target_calories'] for d in dataset)} - {max(d['target_calories'] for d in dataset)}")
    print(f"Unique meals (breakfast): {len(EGYPTIAN_MEALS['breakfast'])}")
    print(f"Unique meals (lunch): {len(EGYPTIAN_MEALS['lunch'])}")
    print(f"Unique meals (dinner): {len(EGYPTIAN_MEALS['dinner'])}")
    print(f"Unique meals (snack): {len(EGYPTIAN_MEALS['snack'])}")
    print(f"Total unique dishes: {sum(len(v) for v in EGYPTIAN_MEALS.values())}")
    
    return dataset


if __name__ == "__main__":
    dataset = generate_dataset(num_samples=3000)
    
    # Show a few examples
    print("\n=== Sample Entries ===")
    for i in range(3):
        sample = dataset[i]
        print(f"\n--- Sample {i+1} ---")
        print(f"INPUT: {sample['input']}")
        print(f"OUTPUT: {sample['output'][:200]}...")
        print(f"Target: {sample['target_calories']} | Actual: {sample['actual_calories']}")

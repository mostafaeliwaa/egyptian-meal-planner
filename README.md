# 🥙 Egyptian Meal Planner — AI Diet Plans in Arabic & English

A generative-AI system that builds a **full-day Egyptian meal plan** (breakfast, lunch, dinner, snack) for any **calorie target**, with protein / carbs / fat per meal. It fine-tunes a **T5-family model** (AraT5 / FLAN-T5) on a custom bilingual dataset and serves it through a **FastAPI** endpoint.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Transformers](https://img.shields.io/badge/🤗%20Transformers-T5-yellow)
![PEFT](https://img.shields.io/badge/LoRA-PEFT-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)

## Example

**Input:** `اعمل خطة وجبات مصرية لـ 1900 سعرة حرارية`

**Output (shortened):**
> **الفطار:** شوفان بالموز واللبن — 300 سعرة | بروتين 12جم · كاربس 55جم · دهون 4جم
> **الغداء:** كشري أصفر مع بيض مسلوق — 450 سعرة | بروتين 22جم · كاربس 55جم · دهون 14جم
> **العشاء:** دجاج مشوي مع سلطة خضراء — …

Works with English prompts too, e.g. *"Suggest Egyptian dishes for a 1400 calorie diet"*.

## What's inside

| Part | Description |
|---|---|
| **Meals database** | 140 hand-curated Egyptian dishes (35 per meal type) with calories and macros — foul, ta'ameya, koshari, sayadeya, molokhia… |
| **Dataset generator** | `create_dataset.py` builds 3,000 Arabic/English prompt → plan pairs (2,400 train / 300 val / 300 test) that hit the calorie target |
| **Fine-tuning** | `train_pro.py` — AraT5-base with **LoRA + 8-bit quantization** (PEFT), 10 epochs |
| **Validation** | `validate_meals.py`, `analyze_meals.py` check calorie accuracy and plan structure |
| **API** | `api_pro.py` — FastAPI service returning a structured JSON plan |

## API

```bash
pip install -r requirements.txt
python train_pro.py                 # fine-tune (saves to model_output_pro/)
uvicorn api_pro:app --reload        # serve
```

```http
POST /api/generate-meal
{ "target_calories": 2000, "language": "ar" }
```

Returns `breakfast`, `lunch`, `dinner`, `snack`, `total_calories` and generation time.

## Project structure

```
├── create_dataset.py     # builds the bilingual training data
├── train_pro.py          # LoRA fine-tuning
├── api.py / api_pro.py   # FastAPI inference services
├── validate_meals.py     # calorie & format checks
├── src/data/meals_db.py  # meals database
├── data/                 # meals DB + train/val/test splits
└── notebooks/            # end-to-end experiment notebook
```

> Trained weights aren't included (size). Run `train_pro.py` to reproduce them.

---
Built by **Mostafa Eliwa** · [GitHub](https://github.com/mostafaeliwaa)

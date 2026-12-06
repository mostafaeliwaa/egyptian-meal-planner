from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import torch
from transformers import T5ForConditionalGeneration, T5Tokenizer
import re
import logging

# ============================================================
# Setup & Initialization
# ============================================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Egyptian Meal Generator AI",
    description="API for generating healthy Egyptian meal plans based on target calories using fine-tuned FLAN-T5",
    version="1.0.0"
)

# Global variables to hold the model and tokenizer
model = None
tokenizer = None
device = None

# Model path (The backend team will place the unzipped model here)
MODEL_PATH = "./model_output/best_model"
MAX_INPUT_LENGTH = 128
MAX_OUTPUT_LENGTH = 512

# ============================================================
# Models
# ============================================================
class MealRequest(BaseModel):
    target_calories: int
    language: str = "ar"  # 'ar' or 'en'

class MealPlanResponse(BaseModel):
    breakfast: str
    lunch: str
    dinner: str
    snack: str
    total_calories: int
    raw_output: str

# ============================================================
# Helper Functions
# ============================================================
def parse_meal_plan(raw_text: str) -> dict:
    """Parse the raw generated text into structured data."""
    parts = raw_text.split(" | ")
    
    parsed = {
        "breakfast": "",
        "lunch": "",
        "dinner": "",
        "snack": "",
        "total_calories": 0
    }
    
    for part in parts:
        part = part.strip()
        if "الفطار:" in part or "Breakfast:" in part:
            parsed["breakfast"] = part.replace("الفطار:", "").replace("Breakfast:", "").strip()
        elif "الغداء:" in part or "Lunch:" in part:
            parsed["lunch"] = part.replace("الغداء:", "").replace("Lunch:", "").strip()
        elif "العشاء:" in part or "Dinner:" in part:
            parsed["dinner"] = part.replace("العشاء:", "").replace("Dinner:", "").strip()
        elif "سناك:" in part or "Snack:" in part:
            parsed["snack"] = part.replace("سناك:", "").replace("Snack:", "").strip()
        elif "إجمالي السعرات:" in part or "total" in part.lower():
            # Extract numbers from total calories string
            match = re.search(r'\d+', part)
            if match:
                parsed["total_calories"] = int(match.group())
                
    return parsed

# ============================================================
# Lifecycle Events
# ============================================================
@app.on_event("startup")
async def load_ai_model():
    """Load the model into memory when the API starts."""
    global model, tokenizer, device
    try:
        logger.info(f"Loading model from {MODEL_PATH}...")
        device = "cuda" if torch.cuda.is_available() else "cpu"
        tokenizer = T5Tokenizer.from_pretrained(MODEL_PATH)
        model = T5ForConditionalGeneration.from_pretrained(MODEL_PATH)
        model.to(device)
        model.eval()
        logger.info(f"Model loaded successfully on {device}!")
    except Exception as e:
        logger.error(f"Failed to load model: {e}")
        logger.warning("Ensure the model files are placed in the correct directory.")

# ============================================================
# API Endpoints
# ============================================================
@app.get("/")
def read_root():
    return {"status": "online", "message": "Egyptian Meal Generator AI is running"}

@app.post("/api/generate-meal", response_model=MealPlanResponse)
async def generate_meal_api(request: MealRequest):
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="AI Model is not loaded properly.")
    
    if request.target_calories < 800 or request.target_calories > 5000:
        raise HTTPException(status_code=400, detail="Target calories must be between 800 and 5000.")
        
    try:
        if request.language == "ar":
            prompt = f"اعمل خطة وجبات مصرية لـ {request.target_calories} سعرة حرارية"
        else:
            prompt = f"Generate an Egyptian meal plan for {request.target_calories} calories"
            
        # Tokenize input
        inputs = tokenizer(
            prompt,
            max_length=MAX_INPUT_LENGTH,
            truncation=True,
            return_tensors="pt"
        ).to(device)
        
        # Generate
        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_length=MAX_OUTPUT_LENGTH,
                num_beams=4,
                length_penalty=1.0,
                no_repeat_ngram_size=3,
                early_stopping=True,
                temperature=0.8,
            )
            
        # Decode
        raw_result = tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # Parse into structured JSON
        structured_plan = parse_meal_plan(raw_result)
        
        return {
            "breakfast": structured_plan["breakfast"],
            "lunch": structured_plan["lunch"],
            "dinner": structured_plan["dinner"],
            "snack": structured_plan["snack"],
            "total_calories": structured_plan["total_calories"],
            "raw_output": raw_result
        }
        
    except Exception as e:
        logger.error(f"Error during generation: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)

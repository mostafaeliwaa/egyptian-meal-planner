from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import re
import logging
import time

# Try to import PEFT for loading LoRA weights if applicable
try:
    from peft import PeftModel
    HAS_PEFT = True
except ImportError:
    HAS_PEFT = False

# ============================================================
# Setup & Initialization
# ============================================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Egyptian Meal Generator AI (PRO)",
    description="Optimized API for generating healthy Egyptian meal plans with ultra-fast response times.",
    version="2.0.0"
)

# Global variables to hold the model and tokenizer
model = None
tokenizer = None
device = None

# Model paths
# Use the original model path if you haven't trained the pro model yet
# MODEL_PATH = "./model_output/best_model" 
MODEL_PATH = "./model_output_pro/best_model"
BASE_MODEL_NAME = "UBC-NLP/AraT5-base" # Change to google/flan-t5-base if you didn't use AraT5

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
    generation_time_sec: float

# ============================================================
# Helper Functions
# ============================================================
def parse_meal_plan(raw_text: str) -> dict:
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
            match = re.search(r'\d+', part)
            if match:
                parsed["total_calories"] = int(match.group())
                
    return parsed

# ============================================================
# Lifecycle Events
# ============================================================
@app.on_event("startup")
async def load_ai_model():
    global model, tokenizer, device
    try:
        device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"Loading model on {device}...")
        
        # Load the base model with FP16 for speed if on GPU
        torch_dtype = torch.float16 if device == "cuda" else torch.float32
        
        try:
            # First try loading as a normal model
            tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
            model = AutoModelForSeq2SeqLM.from_pretrained(
                MODEL_PATH, 
                torch_dtype=torch_dtype
            )
        except Exception:
            # If it fails, try loading as a PEFT (LoRA) model
            logger.info("Normal load failed, attempting to load as PEFT/LoRA model...")
            if not HAS_PEFT:
                raise RuntimeError("Model appears to be a PEFT model, but peft is not installed. Run `pip install peft`")
            
            tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
            base_model = AutoModelForSeq2SeqLM.from_pretrained(
                BASE_MODEL_NAME, 
                torch_dtype=torch_dtype
            )
            model = PeftModel.from_pretrained(base_model, MODEL_PATH)
            # Merge LoRA weights into base model for faster inference
            model = model.merge_and_unload()
            
        model.to(device)
        model.eval()
        
        # PRO Optimization: Compile model using torch.compile (requires PyTorch 2.0+)
        # This speeds up inference by ~20-30%
        if hasattr(torch, "compile") and device == "cuda":
            logger.info("Optimizing model with torch.compile...")
            try:
                model = torch.compile(model)
                logger.info("Model compilation successful.")
            except Exception as e:
                logger.warning(f"torch.compile failed, falling back to standard execution: {e}")

        logger.info(f"Model loaded and optimized successfully!")
    except Exception as e:
        logger.error(f"Failed to load model: {e}")
        logger.warning("Ensure the model files are placed in the correct directory.")

# ============================================================
# API Endpoints
# ============================================================
@app.get("/")
def read_root():
    return {"status": "online", "message": "Egyptian Meal Generator AI (PRO) is running"}

@app.post("/api/generate-meal", response_model=MealPlanResponse)
async def generate_meal_api(request: MealRequest):
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="AI Model is not loaded properly.")
    
    if request.target_calories < 800 or request.target_calories > 5000:
        raise HTTPException(status_code=400, detail="Target calories must be between 800 and 5000.")
        
    try:
        start_time = time.time()
        
        if request.language == "ar":
            prompt = f"اعمل خطة وجبات مصرية لـ {request.target_calories} سعرة حرارية"
        else:
            prompt = f"Generate an Egyptian meal plan for {request.target_calories} calories"
            
        inputs = tokenizer(
            prompt,
            max_length=MAX_INPUT_LENGTH,
            truncation=True,
            return_tensors="pt"
        ).to(device)
        
        # PRO Optimization: Faster and more creative decoding
        with torch.inference_mode(): # inference_mode is faster than no_grad
            outputs = model.generate(
                **inputs,
                max_length=MAX_OUTPUT_LENGTH,
                num_beams=2,              # Reduced beams for faster inference
                do_sample=True,           # Enable sampling for varied outputs
                top_p=0.9,                # Nucleus sampling for high quality
                temperature=0.7,          # Balanced creativity
                length_penalty=1.0,
                no_repeat_ngram_size=3,
                early_stopping=True,
                use_cache=True            # Essential for fast autoregressive generation
            )
            
        raw_result = tokenizer.decode(outputs[0], skip_special_tokens=True)
        structured_plan = parse_meal_plan(raw_result)
        
        end_time = time.time()
        
        return {
            "breakfast": structured_plan["breakfast"],
            "lunch": structured_plan["lunch"],
            "dinner": structured_plan["dinner"],
            "snack": structured_plan["snack"],
            "total_calories": structured_plan["total_calories"],
            "raw_output": raw_result,
            "generation_time_sec": round(end_time - start_time, 2)
        }
        
    except Exception as e:
        logger.error(f"Error during generation: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Use multiple workers for production
    uvicorn.run("api_pro:app", host="0.0.0.0", port=8000, reload=True)

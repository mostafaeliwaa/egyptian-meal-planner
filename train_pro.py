import os
import json
import numpy as np
import torch
from torch.utils.data import Dataset
from transformers import (
    AutoModelForSeq2SeqLM,
    AutoTokenizer,
    Seq2SeqTrainingArguments,
    Seq2SeqTrainer,
    DataCollatorForSeq2Seq,
    EarlyStoppingCallback,
    BitsAndBytesConfig
)
from datasets import Dataset as HFDataset
import evaluate
from collections import Counter
import logging

# [Optional] Install required libraries if not present:
# pip install peft bitsandbytes accelerate evaluate rouge-score

try:
    from peft import get_peft_model, LoraConfig, TaskType, prepare_model_for_kbit_training
except ImportError:
    print("Please install peft: pip install peft")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================================
# Configuration (PRO MODE)
# ============================================================
# AraT5 is generally much better for Arabic than flan-t5, or use flan-t5-large
MODEL_NAME = "UBC-NLP/AraT5-base" # Or "google/flan-t5-large"
OUTPUT_DIR = "./model_output_pro"
DATA_DIR = "./data"
MAX_INPUT_LENGTH = 128
MAX_OUTPUT_LENGTH = 512
BATCH_SIZE = 8 # Can be larger now due to LoRA and 8-bit
GRADIENT_ACCUMULATION_STEPS = 4
NUM_EPOCHS = 10
LEARNING_RATE = 3e-4 # Higher LR is usually better for LoRA
SEED = 42

class EgyptianMealDataset:
    def __init__(self, data_path, tokenizer, max_input_length, max_output_length):
        with open(data_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)
        self.tokenizer = tokenizer
        self.max_input_length = max_input_length
        self.max_output_length = max_output_length
    
    def to_hf_dataset(self):
        inputs = [item["input"] for item in self.data]
        outputs = [item["output"] for item in self.data]
        
        model_inputs = self.tokenizer(
            inputs,
            max_length=self.max_input_length,
            truncation=True,
            padding="max_length",
        )
        
        labels = self.tokenizer(
            outputs,
            max_length=self.max_output_length,
            truncation=True,
            padding="max_length",
        )
        
        label_ids = []
        for label in labels["input_ids"]:
            label_ids.append([
                l if l != self.tokenizer.pad_token_id else -100 for l in label
            ])
        
        model_inputs["labels"] = label_ids
        return HFDataset.from_dict(model_inputs)

def compute_metrics(eval_preds, tokenizer):
    rouge = evaluate.load("rouge")
    preds, labels = eval_preds
    if isinstance(preds, tuple):
        preds = preds[0]
    
    preds = np.where(preds != -100, preds, tokenizer.pad_token_id)
    decoded_preds = tokenizer.batch_decode(preds, skip_special_tokens=True)
    
    labels = np.where(labels != -100, labels, tokenizer.pad_token_id)
    decoded_labels = tokenizer.batch_decode(labels, skip_special_tokens=True)
    
    result = rouge.compute(predictions=decoded_preds, references=decoded_labels, use_stemmer=True)
    return {k: round(v, 4) for k, v in result.items()}

def main():
    print("=" * 60)
    print("👑 PRO MODE: Fine-Tuning with LoRA & 8-Bit Quantization")
    print("=" * 60)
    
    torch.manual_seed(SEED)
    np.random.seed(SEED)
    
    print(f"\n📥 Loading tokenizer: {MODEL_NAME}")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    
    # 1. 8-Bit Quantization for faster training and lower memory footprint
    print(f"\n📥 Loading model in 8-bit mode...")
    quantization_config = BitsAndBytesConfig(
        load_in_8bit=True,
        llm_int8_threshold=6.0
    )
    
    model = AutoModelForSeq2SeqLM.from_pretrained(
        MODEL_NAME,
        quantization_config=quantization_config,
        device_map="auto"
    )
    
    # 2. LoRA Setup (Parameter Efficient Fine-Tuning)
    print("\n⚙️  Applying LoRA configuration...")
    model = prepare_model_for_kbit_training(model)
    lora_config = LoraConfig(
        r=16, 
        lora_alpha=32,
        target_modules=["q", "v"],
        lora_dropout=0.05,
        bias="none",
        task_type=TaskType.SEQ_2_SEQ_LM
    )
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()
    
    print("\n📂 Loading datasets...")
    train_dataset = EgyptianMealDataset(
        os.path.join(DATA_DIR, "train.json"), tokenizer, MAX_INPUT_LENGTH, MAX_OUTPUT_LENGTH
    ).to_hf_dataset()
    
    val_dataset = EgyptianMealDataset(
        os.path.join(DATA_DIR, "val.json"), tokenizer, MAX_INPUT_LENGTH, MAX_OUTPUT_LENGTH
    ).to_hf_dataset()
    
    data_collator = DataCollatorForSeq2Seq(
        tokenizer=tokenizer,
        model=model,
        padding=True,
        max_length=MAX_OUTPUT_LENGTH,
    )
    
    training_args = Seq2SeqTrainingArguments(
        output_dir=OUTPUT_DIR,
        num_train_epochs=NUM_EPOCHS,
        per_device_train_batch_size=BATCH_SIZE,
        per_device_eval_batch_size=BATCH_SIZE,
        gradient_accumulation_steps=GRADIENT_ACCUMULATION_STEPS,
        evaluation_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
        metric_for_best_model="rougeL",
        learning_rate=LEARNING_RATE,
        fp16=True, # Mixed precision for faster training
        predict_with_generate=True,
        generation_max_length=MAX_OUTPUT_LENGTH,
        logging_dir="./logs",
        logging_steps=10,
        report_to="none"
    )
    
    trainer = Seq2SeqTrainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        tokenizer=tokenizer,
        data_collator=data_collator,
        compute_metrics=lambda eval_preds: compute_metrics(eval_preds, tokenizer),
        callbacks=[EarlyStoppingCallback(early_stopping_patience=3)],
    )
    
    print("\n🚀 Starting PRO training...")
    trainer.train()
    
    print(f"\n💾 Saving final best PRO model to {OUTPUT_DIR}/best_model")
    trainer.model.save_pretrained(f"{OUTPUT_DIR}/best_model")
    tokenizer.save_pretrained(f"{OUTPUT_DIR}/best_model")
    print("✅ Training complete!")

if __name__ == "__main__":
    main()

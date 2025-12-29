from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig, get_peft_model, TaskType, prepare_model_for_kbit_training
from datasets import load_dataset
import torch

# پارامترها
MODEL_PATH = "./models/Llama-3-8B-instruct.Q2_K.gguf"
TRAIN_FILE = "./data/farsi/farsi_corpus.txt"  # تغییر برای فیزیک یا آلمانی
OUTPUT_DIR = "./lora_checkpoints/farsi"
LANGUAGE = "fa"
EPOCHS = 3
CHUNK_SIZE = 512

# load model & tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, use_fast=True)
model = AutoModelForCausalLM.from_pretrained(MODEL_PATH, device_map="auto", torch_dtype=torch.float16)

model = prepare_model_for_kbit_training(model)

# تنظیم LoRA
config = LoraConfig(
    r=8,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type=TaskType.CAUSAL_LM
)
model = get_peft_model(model, config)

# دیتاست
dataset = load_dataset("text", data_files={"train": TRAIN_FILE})
def tokenize_function(examples):
    return tokenizer(examples["text"], truncation=True, max_length=CHUNK_SIZE)
tokenized_datasets = dataset.map(tokenize_function, batched=True)

# آموزش
from transformers import TrainingArguments, Trainer

training_args = TrainingArguments(
    output_dir=OUTPUT_DIR,
    per_device_train_batch_size=1,
    num_train_epochs=EPOCHS,
    save_strategy="epoch",
    logging_steps=10,
    fp16=True,
    remove_unused_columns=False
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_datasets["train"]
)

trainer.train()
model.save_pretrained(OUTPUT_DIR)


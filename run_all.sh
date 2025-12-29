#!/bin/bash

# ----------------------------------------
# MotherNeuron: Run All Script 🚀
# ----------------------------------------

# 1️⃣ رفتن به مسیر پروژه
PROJECT_DIR="/mnt/c/SAM ARMAN/MotherNeuron"
if [ ! -d "$PROJECT_DIR" ]; then
    echo "❌ Directory $PROJECT_DIR not found!"
    exit 1
fi
cd "$PROJECT_DIR"

# 2️⃣ فعال کردن محیط مجازی
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    echo "✅ Virtual environment activated."
else
    echo "❌ Virtual environment not found!"
    exit 1
fi

# 3️⃣ اجرای init_ram و predictive_neuron_ram
if [ -f "init_ram.py" ]; then
    python3 init_ram.py
    echo "🧠 Initial RAM ready."
else
    echo "⚠️ init_ram.py not found!"
fi

if [ -f "predictive_neuron_ram.py" ]; then
    python3 predictive_neuron_ram.py
    echo "🤖 AutonomousNeuronRAM updated and decisions applied."
else
    echo "⚠️ predictive_neuron_ram.py not found!"
fi

# 4️⃣ اجرای FastAPI با uvicorn
echo "🚀 Starting FastAPI server..."
uvicorn complete_fastapi_chat:app --host 0.0.0.0 --port 8000 --reload

#!/bin/bash
set -e

# ========= Virtual Environment =========
echo "✅ Activating virtual environment..."
cd /mnt/c/MotherNeuron
source venv/bin/activate

# ========= Directory Setup =========
MEM_DIR="/mnt/c/MotherNeuron/memori/decision_memory"
mkdir -p "$MEM_DIR"
echo "📁 Directory $MEM_DIR checked/created."

# ========= Backup Previous RAM =========
if [ -f "$MEM_DIR/autonomous_neuron_ram.pkl" ]; then
    BACKUP_FILE="$MEM_DIR/backup_$(date +%Y%m%d_%H%M%S).pkl"
    cp "$MEM_DIR/autonomous_neuron_ram.pkl" "$BACKUP_FILE"
    echo "💾 Backup of previous RAM saved to $BACKUP_FILE"
fi

# ========= Initialize RAM =========
python3 <<EOF
import pickle
import os

ram_file = "$MEM_DIR/autonomous_neuron_ram.pkl"

# ایجاد ماتریس نمونه ۵x۵ در صورت نبود RAM
if not os.path.exists(ram_file):
    matrix = [[{"value": 0, "priority": 3, "neuron_state": 0} for _ in range(5)] for _ in range(5)]
    with open(ram_file, "wb") as f:
        pickle.dump(matrix, f)
    print("✅ Initial RAM created successfully!")
else:
    print("🧠 Initial RAM already exists.")
EOF

# ========= Update AutonomousNeuronRAM =========
python3 predictive_neuron_ram.py
echo "🤖 AutonomousNeuronRAM updated and decisions applied."

# ========= Find Free Port =========
PORT=8000
while lsof -i:$PORT >/dev/null; do
    echo "⚠️ Port $PORT is in use. Trying next port..."
    PORT=$((PORT+1))
done

# ========= Start FastAPI Server =========
echo "🚀 Starting FastAPI server on port $PORT..."
uvicorn api.main:app --host 127.0.0.1 --port $PORT --reload


# 🚀 Quick Start Guide - Q.MetaRam

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/mohamadjavad70/qmetaram.git
cd qmetaram
```

### 2. Set Up Python Environment
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
# Install from fixed requirements file
pip install -r requirements-fixed.txt

# Or install from original (may have missing deps)
pip install -r requirements.txt
```

### 4. Download LLM Model (if using LLaMA)
```bash
# Create models directory
mkdir -p models

# Download model (example - adjust based on your needs)
# You'll need to download Llama-3-8B-instruct.Q2_K.gguf
# Place it in: ./models/Llama-3-8B-instruct.Q2_K.gguf
```

### 5. Set Up Configuration
```bash
# Create .env file for configuration
cat > .env << EOF
MODEL_PATH=./models/Llama-3-8B-instruct.Q2_K.gguf
MAX_TOKENS=512
DDOS_THRESHOLD=120
MEMORY_PATH=./memori
EOF
```

### 6. Create Required Directories
```bash
# Create necessary directories
mkdir -p memori/decision_memory
mkdir -p memori/reset_memory
mkdir -p memori/ram_short
mkdir -p memori/ram_long
mkdir -p memori/ram_block
mkdir -p memori/neuron_metaram_memory
mkdir -p static
mkdir -p templates
```

## Running the Application

### Option 1: Basic FastAPI Server (main.py)
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Option 2: Full Chat Interface (fastapi_app.py)
```bash
uvicorn fastapi_app:app --reload --host 0.0.0.0 --port 8000
```

### Option 3: Security Core
```bash
python security_core.py
```

### Option 4: Neural System (Advanced Orchestrator)
```bash
python advanced_orchestrator.py
```

## Testing

### Test the Brain System
```bash
python brain.py
```

### Test the Intelligent Library
```bash
python intelligent_library.py
```

### Test Orchestrator (note: requires missing modules)
```bash
# This will fail until modules/ directory is created
python test_orchestrator.py
```

## API Endpoints

### Chat UI
```
http://localhost:8000/chat-ui
```

### WebSocket
```
ws://localhost:8000/ws
```

### Security Check
```bash
curl -X POST http://localhost:8000/secure \
  -H "Content-Type: application/json" \
  -d '{"data": "سلام، چطوری؟"}'
```

## Common Issues

### Issue 1: Missing `modules` directory
**Error**: `ModuleNotFoundError: No module named 'modules'`

**Solution**: Create placeholder modules:
```bash
mkdir -p modules
touch modules/__init__.py
```

### Issue 2: Path not found `/mnt/c/MotherNeuron/memori`
**Error**: `FileNotFoundError: [Errno 2] No such file or directory`

**Solution**: Update paths in `predictive_neuron_ram.py`:
```python
base_path = "./memori"  # Instead of hardcoded WSL path
```

### Issue 3: LLaMA model not found
**Error**: `FileNotFoundError: ./models/Llama-3-8B-instruct.Q2_K.gguf`

**Solution**: 
- Download the model from Hugging Face
- Update `MODEL_PATH` in your code or `.env`
- Or comment out LLaMA-dependent code for testing

### Issue 4: SQLite thread safety warning
**Warning**: `check_same_thread=False`

**Solution**: Use `aiosqlite` for async operations:
```python
import aiosqlite
conn = await aiosqlite.connect("chat_memory.db")
```

## Project Structure

```
qmetaram/
├── main.py                    # Basic FastAPI server
├── fastapi_app.py            # Full chat interface
├── brain.py                  # Neural system core
├── advanced_orchestrator.py  # Advanced neural orchestration
├── security_core.py          # Security layer
├── intelligent_library.py    # Knowledge library
├── smart_wrapper.py          # Dynamic library loader
├── requirements.txt          # Original dependencies
├── requirements-fixed.txt    # Complete dependencies
├── CODE_REVIEW.md           # Comprehensive code review
├── QUICKSTART.md            # This file
├── memori/                  # Memory storage
├── models/                  # LLM models
├── static/                  # Static files
└── templates/               # HTML templates
```

## Next Steps

1. **Read the Code Review**: Check [`CODE_REVIEW.md`](CODE_REVIEW.md) for detailed analysis
2. **Fix Critical Issues**: Start with the "Must Fix" section
3. **Add Tests**: Create basic unit tests
4. **Improve Documentation**: Add docstrings to functions
5. **Contribute**: Submit pull requests for improvements

## Resources

- **Repository**: https://github.com/mohamadjavad70/qmetaram
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **LLaMA Models**: https://huggingface.co/models

## Support

For issues and questions:
1. Check the [`CODE_REVIEW.md`](CODE_REVIEW.md) for known issues
2. Open an issue on GitHub
3. Review existing code comments (Persian/English)

---

**Happy coding! 🚀**

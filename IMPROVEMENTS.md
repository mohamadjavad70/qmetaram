# 🔧 Suggested Improvements for Q.MetaRam

This document provides specific code improvements and refactoring suggestions.

## 1. Configuration Management

### Create `config.py`
```python
from pathlib import Path
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Paths
    BASE_DIR: Path = Path(__file__).parent
    MODEL_PATH: Path = BASE_DIR / "models" / "Llama-3-8B-instruct.Q2_K.gguf"
    MEMORY_PATH: Path = BASE_DIR / "memori"
    STATIC_DIR: Path = BASE_DIR / "static"
    TEMPLATES_DIR: Path = BASE_DIR / "templates"
    
    # LLM Settings
    MAX_TOKENS: int = 512
    N_CTX: int = 2048
    TEMPERATURE: float = 0.7
    
    # Security
    DDOS_THRESHOLD: int = 120
    API_KEY: Optional[str] = None
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    RELOAD: bool = False
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
```

### Usage
```python
from config import settings

llama = Llama(
    model_path=str(settings.MODEL_PATH),
    n_ctx=settings.N_CTX
)
```

## 2. Fix Hardcoded Paths

### Before (predictive_neuron_ram.py)
```python
base_path = "/mnt/c/MotherNeuron/memori"  # ❌ Windows WSL specific
```

### After
```python
from pathlib import Path
from config import settings

base_path = settings.MEMORY_PATH
base_path.mkdir(parents=True, exist_ok=True)

folders = ["reset_memory", "ram_short", "ram_long", "ram_block", "neuron_metaram_memory"]
decision_path = base_path / "decision_memory"
decision_path.mkdir(parents=True, exist_ok=True)
```

## 3. Improve Error Handling

### Before
```python
try:
    result = process_data()
except:
    pass  # ❌ Silently fails
```

### After
```python
import logging
from fastapi import HTTPException

logger = logging.getLogger(__name__)

try:
    result = process_data()
except ValueError as e:
    logger.error(f"Invalid input: {e}")
    raise HTTPException(status_code=400, detail=f"Invalid input: {str(e)}")
except FileNotFoundError as e:
    logger.error(f"File not found: {e}")
    raise HTTPException(status_code=404, detail=f"Resource not found: {str(e)}")
except Exception as e:
    logger.exception("Unexpected error occurred")
    raise HTTPException(status_code=500, detail="Internal server error")
```

## 4. Thread-Safe Database Access

### Before (fastapi_app.py)
```python
conn = sqlite3.connect("chat_memory.db", check_same_thread=False)  # ❌ Not thread-safe
```

### After
```python
import aiosqlite
from contextlib import asynccontextmanager

class DatabaseManager:
    def __init__(self, db_path: str):
        self.db_path = db_path
    
    @asynccontextmanager
    async def get_connection(self):
        async with aiosqlite.connect(self.db_path) as conn:
            yield conn
    
    async def init_db(self):
        async with self.get_connection() as conn:
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            await conn.commit()

db_manager = DatabaseManager("chat_memory.db")

# Usage in endpoints
async def save_message(role: str, content: str):
    async with db_manager.get_connection() as conn:
        await conn.execute(
            "INSERT INTO messages (role, content) VALUES (?, ?)",
            (role, content)
        )
        await conn.commit()
```

## 5. Add API Authentication

### Create `auth.py`
```python
from fastapi import Security, HTTPException, status
from fastapi.security import APIKeyHeader
from config import settings

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

async def verify_api_key(api_key: str = Security(api_key_header)) -> str:
    if not settings.API_KEY:
        return "development"  # No auth in development
    
    if api_key is None or api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid or missing API key"
        )
    return api_key

# Usage in routes
from auth import verify_api_key

@app.post("/chat")
async def chat(
    request: Request,
    api_key: str = Depends(verify_api_key)
):
    # Your code here
    pass
```

## 6. Consolidate FastAPI Applications

### Create `app.py` as main entry point
```python
from fastapi import FastAPI, WebSocket, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager

from config import settings
from routers import chat, security
from database import db_manager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await db_manager.init_db()
    print(f"🚀 Q.MetaRam started on {settings.HOST}:{settings.PORT}")
    yield
    # Shutdown
    print("👋 Shutting down Q.MetaRam")

app = FastAPI(
    title="Q.MetaRam",
    description="Neural AI Agent System",
    version="0.1.0",
    lifespan=lifespan
)

# Mount static files
settings.STATIC_DIR.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=str(settings.STATIC_DIR)), name="static")

# Include routers
app.include_router(chat.router, prefix="/api/v1")
app.include_router(security.router, prefix="/api/v1")

# Templates
templates = Jinja2Templates(directory=str(settings.TEMPLATES_DIR))

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Q.MetaRam"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD
    )
```

## 7. Improve Security Patterns

### Enhanced Malware Detection
```python
import re
from typing import List, Dict

class SecurityScanner:
    def __init__(self):
        self.patterns = {
            'sql_injection': [
                r"(?i)(union.*select|drop\s+table|delete\s+from|insert\s+into)",
                r"(?i)(exec(\s|\+)+(s|x)p\w+)",
            ],
            'xss': [
                r"(?i)<script[^>]*>.*?</script>",
                r"(?i)javascript:",
                r"(?i)onerror\s*=",
                r"(?i)onload\s*=",
            ],
            'command_injection': [
                r"[;&|]\s*(cat|ls|rm|wget|curl|bash|sh)",
                r"\$\(.*\)",
                r"`.*`",
            ]
        }
    
    def scan(self, text: str) -> Dict[str, List[str]]:
        """Scan text for security threats"""
        threats = {}
        for category, patterns in self.patterns.items():
            matches = []
            for pattern in patterns:
                if re.search(pattern, text):
                    matches.append(pattern)
            if matches:
                threats[category] = matches
        return threats
    
    def clean(self, text: str) -> str:
        """Remove malicious patterns"""
        cleaned = text
        for patterns in self.patterns.values():
            for pattern in patterns:
                cleaned = re.sub(pattern, "", cleaned, flags=re.IGNORECASE)
        return cleaned
    
    def is_safe(self, text: str) -> bool:
        """Check if text is safe"""
        return len(self.scan(text)) == 0
```

## 8. Add Logging System

### Create `logger.py`
```python
import logging
import sys
from pathlib import Path
from datetime import datetime
from pythonjsonlogger import jsonlogger

def setup_logging(log_dir: Path = Path("logs"), level: int = logging.INFO):
    """Setup structured logging"""
    log_dir.mkdir(exist_ok=True)
    
    # Create formatters
    json_formatter = jsonlogger.JsonFormatter(
        "%(timestamp)s %(level)s %(name)s %(message)s",
        rename_fields={"levelname": "level", "name": "logger"}
    )
    
    console_formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
    )
    
    # File handler (JSON)
    log_file = log_dir / f"qmetaram_{datetime.now():%Y%m%d}.log"
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(json_formatter)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(console_formatter)
    
    # Root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)
    
    return root_logger

# Usage
from logger import setup_logging
logger = setup_logging()
logger.info("Application started", extra={"version": "0.1.0"})
```

## 9. Create Module Structure

### Create missing modules
```bash
mkdir -p modules
touch modules/__init__.py
```

### `modules/module_fast_core.py`
```python
import re
from typing import Union

class MathAI:
    """Simple math evaluation AI"""
    
    def evaluate(self, expression: str) -> Union[float, int]:
        # Sanitize input
        clean_expr = re.sub(r'[^0-9+\-*/().\s]', '', expression)
        try:
            result = eval(clean_expr, {"__builtins__": {}})
            return result
        except Exception as e:
            raise ValueError(f"Invalid math expression: {e}")

def eval_math(expression: str) -> Union[float, int]:
    """Evaluate mathematical expression"""
    math_ai = MathAI()
    return math_ai.evaluate(expression)
```

### `modules/module_multi_session.py`
```python
from typing import Dict
import uuid
from datetime import datetime

class SessionManager:
    """Manage multiple chat sessions"""
    
    def __init__(self):
        self.sessions: Dict[str, dict] = {}
    
    def create_session(self) -> str:
        """Create new session"""
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = {
            'created_at': datetime.now(),
            'messages': [],
            'context': {}
        }
        return session_id
    
    async def handle_message(self, session_id: str, message: str) -> dict:
        """Handle message in session context"""
        if session_id not in self.sessions:
            session_id = self.create_session()
        
        session = self.sessions[session_id]
        session['messages'].append({
            'role': 'user',
            'content': message,
            'timestamp': datetime.now()
        })
        
        # Simple echo for now
        response = f"Received: {message}"
        
        session['messages'].append({
            'role': 'assistant',
            'content': response,
            'timestamp': datetime.now()
        })
        
        return {
            'session_id': session_id,
            'output': response,
            'message_count': len(session['messages'])
        }
```

## 10. Add Testing

### `tests/test_security.py`
```python
import pytest
from security_core import detect_language, clean_malware, color_status

def test_detect_language_persian():
    assert detect_language("سلام دنیا") == "FA"

def test_detect_language_english():
    assert detect_language("Hello World") == "EN"

def test_clean_malware_sql():
    dirty = "Hello DROP TABLE users"
    clean = clean_malware(dirty)
    assert "DROP TABLE" not in clean

def test_color_status_green():
    assert color_status("Normal text") == "GREEN"

def test_color_status_red():
    assert color_status("This is an attack") == "RED"
```

### Run tests
```bash
pytest tests/ -v --cov=. --cov-report=html
```

## 11. Docker Support

### Create `Dockerfile`
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements-fixed.txt .
RUN pip install --no-cache-dir -r requirements-fixed.txt

# Copy application
COPY . .

# Create necessary directories
RUN mkdir -p memori/decision_memory models static templates

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Create `docker-compose.yml`
```yaml
version: '3.8'

services:
  qmetaram:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./memori:/app/memori
      - ./models:/app/models
    environment:
      - MODEL_PATH=/app/models/Llama-3-8B-instruct.Q2_K.gguf
      - MAX_TOKENS=512
      - DDOS_THRESHOLD=120
    restart: unless-stopped
```

---

## Implementation Priority

### Phase 1 (Week 1)
- [ ] Create `config.py`
- [ ] Fix hardcoded paths
- [ ] Add proper error handling
- [ ] Create missing modules

### Phase 2 (Week 2)
- [ ] Implement thread-safe database
- [ ] Add API authentication
- [ ] Consolidate FastAPI apps
- [ ] Add logging system

### Phase 3 (Week 3-4)
- [ ] Enhance security scanning
- [ ] Add comprehensive tests
- [ ] Create Docker setup
- [ ] Update documentation

---

See [`CODE_REVIEW.md`](CODE_REVIEW.md) for more details on issues and recommendations.

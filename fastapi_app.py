from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from llama_cpp import Llama
import sqlite3

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# ---------- DB ----------
conn = sqlite3.connect("chat_memory.db", check_same_thread=False)
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS messages (
    role TEXT,
    content TEXT
)
""")
conn.commit()

# ---------- MODEL ----------
llama = Llama(
    model_path="./models/Llama-3-8B-instruct.Q2_K.gguf",
    n_ctx=2048,
    chat_format="llama-3"
)

SYSTEM_PROMPT = {
    "role": "system",
    "content": "You are Q.MetaRam, a sharp, futuristic AI. Be concise, confident, and visionary."
}

@app.get("/chat-ui", response_class=HTMLResponse)
async def chat_ui(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request})

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_msg = data["message"]

    c.execute("INSERT INTO messages VALUES (?, ?)", ("user", user_msg))
    conn.commit()

    messages = [SYSTEM_PROMPT]
    for role, content in c.execute("SELECT role, content FROM messages"):
        messages.append({"role": role, "content": content})

    def stream():
        for chunk in llama.create_chat_completion(
            messages=messages,
            stream=True,
            max_tokens=512,
            temperature=0.7
        ):
            delta = chunk["choices"][0]["delta"].get("content")
            if delta:
                yield delta

    return StreamingResponse(stream(), media_type="text/plain")

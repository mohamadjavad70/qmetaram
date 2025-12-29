from fastapi import FastAPI, Form, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from llama_cpp import Llama
import os

# FastAPI
app = FastAPI()

# اطمینان از وجود فولدر static
os.makedirs("static", exist_ok=True)

# Mount کردن فولدرها
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Load مدل LLaMA
llama = Llama(model_path="./models/Llama-3-8B-instruct.Q2_K.gguf")

# UI route با قالب chat.html
@app.get("/chat-ui", response_class=HTMLResponse)
async def chat_ui(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request})

# API route
@app.post("/chat")
async def chat_endpoint(message: str = Form(...)):
    output = llama(prompt=message, max_tokens=256)
    reply_text = output.get("choices")[0]["text"] if "choices" in output else "خطا در دریافت پاسخ"
    return JSONResponse({"reply": reply_text})

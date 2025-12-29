from fastapi import FastAPI, Request, HTTPException
from datetime import datetime
from collections import defaultdict
import re
import uvicorn

app = FastAPI()

# ──────────────────────────────────────────────
# H nucleus: سیستم مرکزی انرژی/حافظه/ترافیک
# ──────────────────────────────────────────────

traffic_counter = defaultdict(int)
BLOCK_THRESHOLD = 120  # max requests per minute per IP

def nucleus_energy(ip):
    traffic_counter[ip] += 1
    return traffic_counter[ip]

# ──────────────────────────────────────────────
# Quark #1 : ضد دی‌داس
# ──────────────────────────────────────────────

def ddos_filter(ip):
    if nucleus_energy(ip) > BLOCK_THRESHOLD:
        raise HTTPException(status_code=429, detail="DDoS DETECTED & BLOCKED")

# ──────────────────────────────────────────────
# Quark #2 : شناسایی زبان
# ──────────────────────────────────────────────

def detect_language(text):
    persian = re.compile(r"[\u0600-\u06FF]")
    english = re.compile(r"[a-zA-Z]")

    if persian.search(text):
        return "FA"
    if english.search(text):
        return "EN"
    return "UNKNOWN"

# ──────────────────────────────────────────────
# Quark #3 : حذف کد مخرب
# ──────────────────────────────────────────────

malware_patterns = [
    r"(DROP TABLE)",
    r"(SELECT \*)",
    r"(DELETE FROM)",
    r"<script>",
    r"javascript:",
    r"eval\(",
]

def clean_malware(text):
    safe = text
    for pattern in malware_patterns:
        safe = re.sub(pattern, "", safe, flags=re.IGNORECASE)
    return safe

# ──────────────────────────────────────────────
# Quark #4 : لایه رنگ امنیت
# ──────────────────────────────────────────────

def color_status(text):
    if any(p.lower() in text.lower() for p in ["attack", "hack", "ddos"]):
        return "RED"
    if len(text) > 2000:
        return "BLUE"
    return "GREEN"

# ──────────────────────────────────────────────
# Photon stream (log زنده رویدادها)
# ──────────────────────────────────────────────

def photon_log(ip, lang, color):
    print(f"[{datetime.now()}] IP:{ip} | LANG:{lang} | SECURITY:{color}")

# ──────────────────────────────────────────────
# Mother Node API
# ──────────────────────────────────────────────

@app.post("/secure")
async def secure_input(request: Request):
    body = await request.json()
    ip = request.client.host
    content = body.get("data", "")

    ddos_filter(ip)

    lang = detect_language(content)
    safe = clean_malware(content)
    color = color_status(content)

    photon_log(ip, lang, color)

    return {
        "ip": ip,
        "lang": lang,
        "security_color": color,
        "clean_text": safe,
    }

# ──────────────────────────────────────────────

if __name__ == "__main__":
    uvicorn.run("security_core:app", host="0.0.0.0", port=8000)

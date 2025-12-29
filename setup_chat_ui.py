from pathlib import Path

project_dir = Path(__file__).parent

# ساخت فولدر templates
templates_dir = project_dir / "templates"
templates_dir.mkdir(exist_ok=True)

# ساخت فولدر static
static_dir = project_dir / "static"
static_dir.mkdir(exist_ok=True)

# ایجاد فایل نمونه chat_ui.html اگر وجود نداشته باشه
chat_ui_file = templates_dir / "chat_ui.html"
if not chat_ui_file.exists():
    chat_ui_file.write_text("""<!DOCTYPE html>
<html>
<head>
    <title>MotherNeuron Chat</title>
    <link rel="stylesheet" type="text/css" href="/static/style.css">
</head>
<body>
    <h1>هوش مصنوعی MotherNeuron آماده است</h1>
    <div id="chat-container"></div>
    <script src="/static/script.js"></script>
</body>
</html>""")

# ایجاد فایل CSS نمونه
style_file = static_dir / "style.css"
if not style_file.exists():
    style_file.write_text("""body { font-family: Arial, sans-serif; background: #f0f0f0; padding: 20px; }""")

# ایجاد فایل JS نمونه
script_file = static_dir / "script.js"
if not script_file.exists():
    script_file.write_text("""console.log("MotherNeuron Chat Ready");""")

print("Templates و Static برای chat-ui ایجاد شدند ✅")

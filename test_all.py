import sys
import importlib

packages = [
    'fastapi', 'uvicorn', 'pydantic', 'pandas', 'numpy',
    'llama_cpp_python', 'spacy', 'transformers', 'huggingface_hub', 'PyQt5'
]

print('----------------------------------------')
for pkg in packages:
    try:
        importlib.import_module(pkg)
        print(f'✅ {pkg} نصب و قابل استفاده است.')
    except Exception as e:
        print(f'❌ {pkg} مشکل دارد: {e}')
print('----------------------------------------')

# تست spaCy مدل انگلیسی
try:
    import spacy
    nlp = spacy.load('en_core_web_sm')
    print('✅ spaCy مدل en_core_web_sm قابل استفاده است.')
except Exception as e:
    print(f'❌ spaCy مدل en_core_web_sm مشکل دارد: {e}')

# تست PyQt5 باز کردن یک پنجره ساده
try:
    from PyQt5.QtWidgets import QApplication, QLabel
    app = QApplication(sys.argv)
    label = QLabel('PyQt5 تست موفق ✅')
    label.show()
    print('✅ PyQt5 پنجره آماده است، پنجره باز می‌شود.')
    app.exit()
except Exception as e:
    print(f'❌ PyQt5 مشکل دارد: {e}')


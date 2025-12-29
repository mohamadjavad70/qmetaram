import subprocess
import sys

libraries = [
    # زمین‌شناسی و جغرافیا
    "geopandas", "rasterio", "shapely",
    # بهبود حال زمین و محیط زیست
    "climate-indices", "pyproj", "netCDF4",
    # انسان‌شناسی و جامعه‌شناسی
    "nltk", "spacy", "pandas",
    # ریاضی پیشرفته و ساده
    "numpy", "scipy", "sympy",
    # فیزیک و فیزیک کوانتوم
    "qiskit", "cirq", "pyquante2",
    # امنیت شبکه
    "scapy", "paramiko", "cryptography",
    # تبلیغات و بازاریابی
    "beautifulsoup4", "requests", "pandas",
    # الگوریتم‌ها و داده‌ساختار
    "networkx", "pygraphviz",
    # کهکشان‌شناسی و نجوم
    "astropy", "astroquery", "matplotlib",
    # سلامت و بیولوژی
    "biopython", "pandas", "scikit-learn",
    # زبان‌شناسی و NLP
    "nltk", "spacy", "textblob",
    # موسیقی و صدا
    "librosa", "pydub", "soundfile",
    # انیمیشن و گرافیک
    "manim", "pygame", "matplotlib"
]

print("در حال نصب کتابخانه‌ها...")

for lib in libraries:
    print(f"در حال نصب: {lib}")
    subprocess.check_call([sys.executable, "-m", "pip", "install", lib])

print("همه کتابخانه‌ها نصب شدند و آماده استفاده هستند!")

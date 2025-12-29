#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
smart_wrapper.py
- بارگذاری داینامیک کتابخونه‌ها
- تشخیص گروه کتابخونه بر اساس سوال
- آماده‌سازی برای main.py بدون تغییر
"""

import importlib
import sys
from pathlib import Path

# مسیر utils (کتابخونه‌ها)
LIB_PATH = "./utils"
sys.path.append(LIB_PATH)

# گروه‌بندی کتابخونه‌ها
lib_groups = {
    "math": ["numpy", "scipy", "sympy", "mpmath", "pandas", "matplotlib.pyplot"],
    "geo": ["geopandas", "shapely", "cartopy", "pyproj", "metpy", "xarray"],
    "astro": ["astropy", "astroquery", "sunpy"],
    "ai": ["langchain", "llama_index"]
}

# دیکشنری کتابخونه‌های load شده
loaded_libs = {}

def load_libraries(groups_to_load=None):
    global loaded_libs
    for group, libs in lib_groups.items():
        if groups_to_load is not None and group not in groups_to_load:
            continue
        if group not in loaded_libs:
            loaded_libs[group] = {}
        for lib in libs:
            try:
                module = importlib.import_module(lib)
                loaded_libs[group][lib] = module
                print(f"[OK] {lib} loaded for {group}")
            except ImportError:
                print(f"[ERROR] {lib} not installed")
    return loaded_libs

def select_libs(question: str):
    selected_groups = []
    q = question.lower()
    if any(k in q for k in ["matrix", "integral", "equation", "derivative", "sum", "plot"]):
        selected_groups.append("math")
    if any(k in q for k in ["star", "planet", "galaxy", "sun", "moon"]):
        selected_groups.append("astro")
    if any(k in q for k in ["map", "earth", "temperature", "latitude", "longitude", "weather"]):
        selected_groups.append("geo")
    if any(k in q for k in ["llama", "ai", "agent", "model"]):
        selected_groups.append("ai")
    return selected_groups

# === مثال استفاده ===
if __name__ == "__main__":
    question = input("Enter your question: ")
    groups_needed = select_libs(question)
    print(f"Groups detected: {groups_needed}")
    final_libs = load_libraries(groups_needed)

    # main.py بدون تغییر
    try:
        from main import ask_question
        answer = ask_question(question)
        print(f"\nAnswer from main.py: {answer}")
    except ImportError:
        print("main.py not found or ask_question missing")


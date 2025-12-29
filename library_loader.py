# library_loader.py
import importlib
import os
import sys

# مسیر کتابخونه‌ها
LIB_PATH = "./utils"
sys.path.append(LIB_PATH)

# دیکشنری گروه‌بندی شده کتابخونه‌ها
lib_groups = {
    "math": ["numpy", "scipy", "sympy", "mpmath", "pandas"],
    "geo": ["geopandas", "shapely", "cartopy", "pyproj", "metpy", "xarray"],
    "astro": ["astropy", "astroquery", "sunpy"],
    "ai": ["langchain", "llama_index"]
}

# تابع بارگذاری داینامیک
def load_libraries(groups_to_load=None):
    loaded_libs = {}
    for group, libs in lib_groups.items():
        if groups_to_load is not None and group not in groups_to_load:
            continue
        loaded_libs[group] = {}
        for lib in libs:
            try:
                module = importlib.import_module(lib)
                loaded_libs[group][lib] = module
                print(f"[OK] {lib} loaded for {group}")
            except ImportError:
                print(f"[ERROR] {lib} not installed")
    return loaded_libs

# تابع هوشمند برای تشخیص کتابخونه مورد نیاز
def select_libs(question: str, loaded_libs: dict):
    """
    مثال ساده:
    - اگر تو سوال کلماتی مثل 'matrix' یا 'integral' بود → math
    - اگر 'star' یا 'planet' بود → astro
    - اگر 'map' یا 'temperature' بود → geo
    """
    selected_groups = []
    q = question.lower()
    if any(k in q for k in ["matrix", "integral", "equation", "derivative", "sum"]):
        selected_groups.append("math")
    if any(k in q for k in ["star", "planet", "galaxy", "sun", "moon"]):
        selected_groups.append("astro")
    if any(k in q for k in ["map", "earth", "temperature", "latitude", "longitude", "weather"]):
        selected_groups.append("geo")
    if any(k in q for k in ["llama", "ai", "agent", "model"]):
        selected_groups.append("ai")
    return selected_groups

# مثال استفاده:
# loaded = load_libraries()
# groups_needed = select_libs("Compute integral and plot a graph for star data", loaded)
# final_libs = load_libraries(groups_needed)

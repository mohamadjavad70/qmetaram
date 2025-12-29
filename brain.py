import os
import importlib.util
import sys

# مسیر هورمون‌ها و سایر ماژول‌ها
HORMONE_PATH = os.path.join(os.getcwd(), "hormones")
sys.path.append(HORMONE_PATH)

# لیست هورمون‌ها
hormones = ["serotonin", "dopamine", "norepinephrine"]

# بارگذاری هورمون‌ها
loaded_hormones = {}
print("[BRAIN] Loading hormones...")
for hormone in hormones:
    try:
        spec = importlib.util.find_spec(hormone)
        if spec:
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            loaded_hormones[hormone] = module
            print(f"[HORMONE] Loaded {hormone}")
        else:
            print(f"[HORMONE] Module {hormone} not found")
    except Exception as e:
        print(f"[HORMONE] Error loading {hormone}: {e}")

# پیدا کردن entry point ها
def guess_entry_points():
    entry_points = []
    for root, dirs, files in os.walk("."):
        for file in files:
            if file.endswith(".py") and "test" not in file and file != "brain.py":
                entry_points.append(os.path.join(root, file))
    return entry_points

# اجرای مغز
def run_brain():
    print("[BRAIN] Connecting modules...")
    # اینجا می‌تونیم ماژول‌ها رو با هم سینک کنیم
    for hormone, module in loaded_hormones.items():
        if hasattr(module, "release"):
            module.release()

    print("[BRAIN] Guessing entry points...")
    for ep in guess_entry_points():
        print(f"[BRAIN] Possible entry point: {ep}")

    print("[BRAIN] Brain is active! Monitoring actions...")

if __name__ == "__main__":
    run_brain()


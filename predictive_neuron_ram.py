import os
import random
import pickle

# مسیر پروژه
base_path = "/mnt/c/MotherNeuron/memori"
folders = ["reset_memory", "ram_short", "ram_long", "ram_block", "neuron_metaram_memory"]
decision_path = os.path.join(base_path, "decision_memory")
os.makedirs(decision_path, exist_ok=True)

# تابع ادغام داده‌ها
def merge_ram_folders(folders, base_path):
    data = {}
    for folder in folders:
        path = os.path.join(base_path, folder)
        if os.path.exists(path):
            for fname in os.listdir(path):
                fpath = os.path.join(path, fname)
                try:
                    with open(fpath, "r") as f:
                        content = f.read()
                    key = fname if fname not in data else f"{folder}_{fname}"
                    data[key] = content
                except:
                    data[f"{folder}_{fname}_rand"] = str(random.randint(0,255))
    return data

ram_data = merge_ram_folders(folders, base_path)

# کلاس NeuronRAM تصمیم‌گیرنده خودکار
class AutonomousNeuronRAM:
    def __init__(self, data, rows=16, cols=16):
        self.rows = rows
        self.cols = cols
        self.matrix = [[{"control":0, "read":0, "value":None, "neuron_state":0, "priority":0} for _ in range(cols)] for _ in range(rows)]
        self.short_term = []
        self.long_term = []
        self.load_data(data)
    
    def load_data(self, data):
        keys = list(data.keys())
        index = 0
        for r in range(self.rows):
            for c in range(self.cols):
                if index < len(keys):
                    self.matrix[r][c]["value"] = data[keys[index]]
                    self.matrix[r][c]["priority"] = random.randint(1,5)
                    index += 1
                else:
                    self.matrix[r][c]["value"] = str(random.randint(0,255))
                    self.matrix[r][c]["priority"] = 1

    # خواندن سلول با ثبت در حافظه کوتاه
    def read(self, r, c):
        cell = self.matrix[r][c]
        cell["read"] = 1
        cell["neuron_state"] = 1
        self.short_term.append(cell["value"])
        return cell["value"]
    
    # نوشتن سلول و تصمیم‌گیری خودکار
    def write(self, r, c, value, priority=3):
        cell = self.matrix[r][c]
        cell["control"] = 1
        cell["value"] = value
        cell["neuron_state"] = 1
        cell["priority"] = priority
        # تصمیم خودکار: کجا ذخیره شود
        if priority >= 4:
            self.long_term.append(value)
        else:
            self.short_term.append(value)
        return True
    
    # تصمیم‌گیری هوشمند خودکار برای پاکسازی یا انتقال
    def auto_decision(self):
        for r in range(self.rows):
            for c in range(self.cols):
                cell = self.matrix[r][c]
                if cell["priority"] <= 1:  # داده کم‌اهمیت
                    cell["value"] = None
                    cell["neuron_state"] = 0
                elif cell["priority"] >= 4 and cell["value"] not in self.long_term:
                    self.long_term.append(cell["value"])
    
    # انتشار نورونی
    def propagate(self):
        new_matrix = [[cell.copy() for cell in row] for row in self.matrix]
        for r in range(self.rows):
            for c in range(self.cols):
                if self.matrix[r][c]["neuron_state"] == 1:
                    for dr in [-1,0,1]:
                        for dc in [-1,0,1]:
                            nr, nc = r+dr, c+dc
                            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                                new_matrix[nr][nc]["neuron_state"] = 1
        self.matrix = new_matrix

    # مرتب‌سازی بر اساس اولویت
    def smart_sort(self):
        flat_list = [cell for row in self.matrix for cell in row]
        flat_list.sort(key=lambda x: x["priority"], reverse=True)
        index = 0
        for r in range(self.rows):
            for c in range(self.cols):
                self.matrix[r][c] = flat_list[index]
                index += 1
    
    # ذخیره RAM
    def save(self, path):
        with open(os.path.join(path,"autonomous_neuron_ram.pkl"), "wb") as f:
            pickle.dump(self.matrix, f)

# استفاده عملی
auto_vram = AutonomousNeuronRAM(ram_data)
auto_vram.write(0,0,"SMART_DECISION_NEURON", priority=5)
auto_vram.propagate()
auto_vram.auto_decision()
auto_vram.smart_sort()
auto_vram.save(decision_path)
print("✅ AutonomousNeuronRAM ready, decisions applied and saved!")


import threading
import time
import json
import random
from datetime import datetime
from api.main import MainBrain
  # ماین اصلی تغییر نمی‌کنه

# ------------------------
# نورون پیشرفته با GD و انتقال توکن
# ------------------------
class Neuron:
    def __init__(self, id, parent=None, memory=None, tokens=10):
        self.id = id
        self.parent_id = parent.id if parent else None
        self.memory = memory.copy() if memory else {}
        self.tokens = tokens
        self.children = []
        self.synapses = {}  # اتصال به سایر نورون‌ها
        self.lang = "en"
        self.weights = random.random()  # وزن ساده برای GD

    def learn(self, target=1.0):
        """Gradient Descent ساده برای یادگیری وزن"""
        prediction = sum(self.memory.values()) if self.memory else 0
        error = target - prediction
        self.weights += 0.1 * error  # GD ساده
        self.memory[f"learned_{datetime.now().isoformat()}"] = {"prediction": prediction, "error": error}
        self.tokens -= 1
        return self.memory

    def replicate(self):
        """تولید نورون فرزند در صورت داشتن توکن کافی"""
        if self.tokens > 2:
            child_id = f"{self.id}_{len(self.children)+1}"
            child = Neuron(id=child_id, parent=self, tokens=5)
            self.children.append(child)
            self.tokens -= 2
            child.connect(self)  # سیناپس با والد
            return child
        return None

    def connect(self, other_neuron):
        """سیناپس با نورون دیگر و انتقال توکن"""
        self.synapses[other_neuron.id] = other_neuron
        if self.tokens > 0 and random.random() > 0.5:
            transfer = 1
            self.tokens -= transfer
            other_neuron.tokens += transfer

    def share_language(self):
        """یادگیری مشترک چندزبانه"""
        for n in self.synapses.values():
            if n.lang != self.lang and random.random() > 0.5:
                n.lang = self.lang  # ساده: کپی زبان والد/همسایه

    def export(self):
        return {
            "neuron_id": self.id,
            "parent_id": self.parent_id,
            "tokens": self.tokens,
            "memory": self.memory,
            "children": [c.id for c in self.children],
            "synapses": list(self.synapses.keys()),
            "lang": self.lang,
            "weights": self.weights
        }


# ------------------------
# اورکستر پیشرفته با GD و شبکه توکن
# ------------------------
class AdvancedOrchestrator:
    def __init__(self, main_brain):
        self.brain = main_brain
        self.neurons = []
        self.counter = 0
        self.active = True
        self.language_rules = {"en": {}, "fa": {}}

    def add_language(self, lang_code, rules):
        self.language_rules[lang_code] = rules

    def create_neuron(self, parent=None):
        self.counter += 1
        neuron = Neuron(
            id=f"N{self.counter}",
            parent=parent,
            memory=self.brain.memory
        )
        if parent:
            parent.children.append(neuron)
            neuron.connect(parent)
        self.neurons.append(neuron)
        return neuron

    def run_cycle(self):
        while self.active:
            neuron = random.choice(self.neurons) if self.neurons else self.create_neuron()
            neuron.learn(target=1.0)
            neuron.share_language()  # یادگیری مشترک

            # تکثیر
            if random.random() > 0.4:
                child = neuron.replicate()
                if child:
                    self.neurons.append(child)

            # سیناپس بین نورون‌ها
            if len(self.neurons) > 1 and random.random() > 0.7:
                target = random.choice(self.neurons)
                if target.id != neuron.id:
                    neuron.connect(target)

            self.save_to_server(neuron)
            time.sleep(69)

    def save_to_server(self, neuron):
        data = neuron.export()
        filename = f"neuron_{neuron.id}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"✅ Neuron {neuron.id} saved | Tokens: {neuron.tokens} | Lang: {neuron.lang}")

    def start(self):
        thread = threading.Thread(target=self.run_cycle, daemon=True)
        thread.start()


# ------------------------
# استفاده
# ------------------------
data = {
    "A": [10,20,30,40,50,60,70,80,90,100],
    "B": [5,15,25,35,45,55,65,75,85,95],
    "C": ["Hello","World","Python","Excel","AI","Data","ML","Code","Test","End"]
}

brain = MainBrain(data)
brain.analyze_numbers()
brain.analyze_text()

orch = AdvancedOrchestrator(brain)
orch.add_language("de", {"grammar": "basic german rules"})
orch.add_language("newlang", {"syntax": "custom designed"})
orch.start()


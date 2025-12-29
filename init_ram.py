import pickle

# ایجاد ماتریس RAM نمونه 5x5
matrix = [[{"value": 0, "priority": 3, "neuron_state": 0} for _ in range(5)] for _ in range(5)]

# ذخیره در پوشه decision_memory
with open("memori/decision_memory/autonomous_neuron_ram.pkl", "wb") as f:
    pickle.dump(matrix, f)

print("✅ Initial RAM created successfully!")


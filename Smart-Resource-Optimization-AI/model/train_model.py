import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "cloud_usage.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model", "resource_model.pkl")

data = pd.read_csv(DATA_PATH)
X = data[["cpu_usage", "memory_usage", "network_usage", "vm_count"]]
y = data["recommendation"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, MODEL_PATH)
print("AI model trained successfully!")
print(f"Model saved at: {MODEL_PATH}")

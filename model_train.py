import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib

# Load TON_IoT dataset (adjust path)
df = pd.read_csv("TON_IoT.csv")

# ✅ Select relevant numeric features (adjust based on dataset columns)
features = ['temp', 'cpu', 'memory', 'network']
data = df[features]

# Normalize data
scaler = StandardScaler()
data_scaled = scaler.fit_transform(data)

# Train Isolation Forest model
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(data_scaled)

# Save model and scaler
joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("✅ Model and scaler saved successfully!")

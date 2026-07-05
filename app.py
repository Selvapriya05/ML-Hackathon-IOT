from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import joblib
import random

app = Flask(__name__)

# Load trained model & scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files['file']
        df = pd.read_csv(file)

        features = ['temp', 'cpu', 'memory', 'network']
        data = scaler.transform(df[features])
        preds = model.predict(data)

        df['status'] = ['Normal' if p == 1 else 'Anomaly' for p in preds]
        results = df.to_dict(orient='records')

        return render_template("index.html", results=results)
    return render_template("index.html")

@app.route("/simulate", methods=["POST"])
def simulate():
    temperature = round(random.uniform(20, 80), 2)
    cpu_usage = round(random.uniform(20, 90), 2)
    memory_usage = round(random.uniform(30, 95), 2)
    network_traffic = round(random.uniform(100, 600), 2)

    sample = np.array([[temperature, cpu_usage, memory_usage, network_traffic]])
    sample_scaled = scaler.transform(sample)
    prediction = model.predict(sample_scaled)[0]
    status = "Anomaly" if prediction == -1 else "Normal"

    return jsonify({
        "temperature": temperature,
        "cpu_usage": cpu_usage,
        "memory_usage": memory_usage,
        "network_traffic": network_traffic,
        "status": status
    })

if __name__ == "__main__":
    app.run(debug=True)

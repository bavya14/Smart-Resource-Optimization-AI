from flask import Flask, render_template, request, jsonify
import os
import joblib
import numpy as np

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "resource_model.pkl")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "Model not found. Run: python model/train_model.py"
    )

model = joblib.load(MODEL_PATH)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        cpu = float(data["cpu"])
        memory = float(data["memory"])
        network = float(data["network"])
        vm_count = int(data["vm_count"])

        if not (0 <= cpu <= 100 and 0 <= memory <= 100 and 0 <= network <= 100):
            raise ValueError("CPU, Memory and Network usage must be between 0 and 100.")

        if vm_count < 1:
            raise ValueError("VM count must be at least 1.")

        features = np.array([[cpu, memory, network, vm_count]])
        prediction = model.predict(features)[0]

        if prediction == "Scale Up":
            message = "High resource utilization detected. The system recommends increasing cloud resources."
        elif prediction == "Scale Down":
            message = "Low resource utilization detected. The system recommends reducing cloud resources to optimize cost."
        else:
            message = "Resource utilization is stable. Current cloud resources can be maintained."

        return jsonify({
            "success": True,
            "recommendation": prediction,
            "message": message
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400

if __name__ == "__main__":
    app.run(debug=True)

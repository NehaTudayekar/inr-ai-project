from flask import Flask, request, jsonify
import joblib
import numpy as np
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

model = joblib.load("models/svr_model.joblib")

@app.route("/")
def home():
    return "Backend Running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    try:
        age = float(data["age"])
        gender = 1 if data["gender"] == "Male" else 0
        prev_inr = float(data["previous_inr"])
        curr_inr = float(data["current_inr"])
        prev_dose = float(data["previous_dose"])

        # Safety check (from paper)
        if curr_inr < 2 or curr_inr > 4:
            return jsonify({"error": "Contact Physician"})

        features = np.array([[age, gender, prev_inr, curr_inr, prev_dose]])
        prediction = model.predict(features)[0]

        # Convert to weekly doses
        weekly = [round(prediction) for _ in range(7)]

        return jsonify({
            "daily_dose": round(prediction, 2),
            "weekly_dose": weekly
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
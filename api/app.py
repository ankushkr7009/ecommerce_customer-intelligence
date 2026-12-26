
from flask import Flask, request, jsonify, send_from_directory
import joblib
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DASHBOARD_DIR = os.path.abspath(
    os.path.join(BASE_DIR, "../dashboard")
)

app = Flask(
    __name__,
    static_folder=DASHBOARD_DIR,
    static_url_path="/dashboard"
)

# Load trained model and features
model_path = os.path.join(
    BASE_DIR, "../models/xgboost_churn_model.pkl"
)

features_path = os.path.join(
    BASE_DIR, "../models/churn_features.pkl"
)

model = joblib.load(model_path)
features = joblib.load(features_path)


# Homepage
@app.route("/")
def home():
    return send_from_directory(DASHBOARD_DIR, "index.html")


# Prediction API
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({"error": "No JSON data received"}), 400

        frequency = float(data["Frequency"])
        monetary = float(data["Monetary"])

        if frequency < 0 or monetary < 0:
            return jsonify({
                "error": "Values cannot be negative"
            }), 400

        input_data = pd.DataFrame(
            [[frequency, monetary]],
            columns=features
        )

        prediction = int(model.predict(input_data)[0])

        probability = float(
            model.predict_proba(input_data)[0][1]
        )

        result = {
            "prediction": prediction,
            "churn_status": (
                "Churn" if prediction == 1 else "Active"
            ),
            "churn_probability": round(probability, 4)
        }

        return jsonify(result)

    except (KeyError, TypeError, ValueError) as e:
        return jsonify({"error": str(e)}), 400

    except Exception as e:
        app.logger.exception("Prediction failed")
        return jsonify({
            "error": "Prediction could not be completed"
        }), 500



# Bulk customer churn prediction for Power BI
@app.route("/predict_bulk", methods=["POST"])
def predict_bulk():
    try:
        data = request.get_json()

        if not data or "customers" not in data:
            return jsonify({
                "error": "Please provide a customers list"
            }), 400

        customers = data["customers"]

        if not isinstance(customers, list) or len(customers) == 0:
            return jsonify({
                "error": "Customers list cannot be empty"
            }), 400

        input_df = pd.DataFrame(customers)

        required_columns = ["Frequency", "Monetary"]

        if not all(col in input_df.columns for col in required_columns):
            return jsonify({
                "error": "Frequency and Monetary are required"
            }), 400

        if input_df[required_columns].isnull().any().any():
            return jsonify({
                "error": "Frequency and Monetary cannot be empty"
            }), 400

        if (input_df[required_columns] < 0).any().any():
            return jsonify({
                "error": "Values cannot be negative"
            }), 400

        # Use exactly the features expected by the saved model
        model_input = input_df[features]

        predictions = model.predict(model_input)
        probabilities = model.predict_proba(model_input)[:, 1]

        results = []

        for i in range(len(input_df)):
            results.append({
                "CustomerID": (
                    input_df.iloc[i]["CustomerID"]
                    if "CustomerID" in input_df.columns
                    else None
                ),
                "Frequency": float(input_df.iloc[i]["Frequency"]),
                "Monetary": float(input_df.iloc[i]["Monetary"]),
                "Churn_Prediction": int(predictions[i]),
                "Churn_Probability": round(float(probabilities[i]), 4),
                "Churn_Status": (
                    "Churn" if predictions[i] == 1 else "Active"
                )
            })

        return jsonify({
            "total_customers": len(results),
            "results": results
        })

    except Exception as e:
        app.logger.exception("Bulk prediction failed")
        return jsonify({
            "error": "Bulk prediction failed"
        }), 500



if __name__ == "__main__":
    app.run(debug=True)

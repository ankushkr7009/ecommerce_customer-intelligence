
import joblib
import pandas as pd

model = joblib.load("models/xgboost_churn_model.pkl")
features = joblib.load("models/churn_features.pkl")

print("Model loaded:", type(model).__name__)
print("Features:", features)
print("Expected features:", model.n_features_in_)

sample = pd.DataFrame(
    [[3, 1500.0]],
    columns=features
)

prediction = model.predict(sample)[0]
probability = model.predict_proba(sample)[0][1]

print("Prediction:", prediction)
print("Churn probability:", round(float(probability) * 100, 2), "%")

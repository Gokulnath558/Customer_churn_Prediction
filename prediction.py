import joblib
import pandas as pd
from database_connection import connection

# Load trained model
try:
    model = joblib.load("models/churn_model.pkl")
except Exception:
    model = None

def predict_customer(user_input):
    if model is None:
        return "Model Error"

    # Define the exact columns the model was trained on
    feature_order = [
        "gender", "SeniorCitizen", "Partner", "Dependents",
        "tenure", "PhoneService", "MultipleLines", "InternetService",
        "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport",
        "StreamingTV", "StreamingMovies", "Contract", "PaperlessBilling",
        "PaymentMethod", "MonthlyCharges", "TotalCharges"
    ]

    # Create DataFrame from user input with correct order
    sample = {}
    for feature in feature_order:
        val = user_input.get(feature)
        if val is None:
            if feature in ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]: val = 0
            else: val = "No"
        sample[feature] = val

    df = pd.DataFrame([sample])
    
    # Force Numeric Types
    df["SeniorCitizen"] = pd.to_numeric(df["SeniorCitizen"], errors="coerce").fillna(0).astype(int)
    df["tenure"] = pd.to_numeric(df["tenure"], errors="coerce").fillna(1).astype(int)
    df["MonthlyCharges"] = pd.to_numeric(df["MonthlyCharges"], errors="coerce").fillna(0.0)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0.0)

    # Perform Prediction
    try:
        prediction = model.predict(df)
        result = str(prediction[0])
        return result
    except Exception:
        return "Prediction Error"

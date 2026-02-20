import os
import pandas as pd
import joblib

DATA_PATH = "data/mars_colony_data.csv"

def predict_resources():
    if not os.path.exists("models/oxygen_risk_model.pkl"):
        raise FileNotFoundError("❌ Model missing. Run train_model.py first.")

    df = pd.read_csv(DATA_PATH)

    oxygen_model = joblib.load("models/oxygen_risk_model.pkl")
    water_model = joblib.load("models/water_risk_model.pkl")
    survival_model = joblib.load("models/survival_model.pkl")
    scaler = joblib.load("models/scaler.pkl")
    feature_cols = joblib.load("models/feature_columns.pkl")

    X = df[feature_cols]
    X_scaled = scaler.transform(X)

    df["predicted_oxygen_risk"] = oxygen_model.predict(X_scaled)
    df["predicted_water_risk"] = water_model.predict(X_scaled)
    df["predicted_survival_probability"] = survival_model.predict(X_scaled)

    # AI Resource allocation decision
    df["ai_action"] = "NORMAL"
    df.loc[df["predicted_oxygen_risk"] > 60, "ai_action"] = "INCREASE_OXYGEN_PRODUCTION"
    df.loc[df["predicted_water_risk"] > 50, "ai_action"] = "RESTRICT_WATER_USAGE"
    df.loc[df["predicted_survival_probability"] < 0.60, "ai_action"] = "EMERGENCY_PROTOCOL"

    os.makedirs("outputs", exist_ok=True)
    df.to_csv("outputs/predictions.csv", index=False)

    print("✅ Predictions saved: outputs/predictions.csv")
    return df

if __name__ == "__main__":
    predict_resources()

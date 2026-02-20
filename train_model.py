import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor

DATA_PATH = "data/mars_colony_data.csv"

def train_models():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError("❌ Dataset missing. Run generate_dataset.py first.")

    df = pd.read_csv(DATA_PATH)

    feature_cols = [
        "crew_size", "oxygen_level", "water_reserve", "food_reserve",
        "solar_energy", "reactor_energy", "dust_storm_intensity",
        "radiation_level", "temperature",
        "oxygen_consumption", "water_consumption", "food_consumption",
        "energy_consumption"
    ]

    X = df[feature_cols]

    y_oxygen_risk = df["oxygen_risk_score"]
    y_water_risk = df["water_risk_score"]
    y_survival = df["survival_probability"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    oxygen_model = RandomForestRegressor(n_estimators=400, max_depth=14, random_state=42)
    water_model = RandomForestRegressor(n_estimators=400, max_depth=14, random_state=42)
    survival_model = RandomForestRegressor(n_estimators=450, max_depth=14, random_state=42)

    oxygen_model.fit(X_scaled, y_oxygen_risk)
    water_model.fit(X_scaled, y_water_risk)
    survival_model.fit(X_scaled, y_survival)

    os.makedirs("models", exist_ok=True)
    joblib.dump(oxygen_model, "models/oxygen_risk_model.pkl")
    joblib.dump(water_model, "models/water_risk_model.pkl")
    joblib.dump(survival_model, "models/survival_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")
    joblib.dump(feature_cols, "models/feature_columns.pkl")

    print("✅ Models trained and saved successfully")

if __name__ == "__main__":
    train_models()

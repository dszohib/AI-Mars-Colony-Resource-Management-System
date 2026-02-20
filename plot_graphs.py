import os
import pandas as pd
import matplotlib.pyplot as plt

def plot_graphs():
    if not os.path.exists("outputs/predictions.csv"):
        raise FileNotFoundError("❌ predictions.csv missing. Run predict_resources.py first.")

    df = pd.read_csv("outputs/predictions.csv")

    os.makedirs("outputs", exist_ok=True)

    # Oxygen risk distribution
    plt.figure(figsize=(10, 6))
    df["predicted_oxygen_risk"].plot(kind="hist", bins=30)
    plt.title("Predicted Oxygen Risk Distribution")
    plt.xlabel("Oxygen Risk Score")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("outputs/oxygen_risk_distribution.png")
    plt.close()

    # Survival probability over time
    plt.figure(figsize=(10, 6))
    plt.plot(df["day"], df["predicted_survival_probability"])
    plt.title("Predicted Survival Probability Over Mission Days")
    plt.xlabel("Day")
    plt.ylabel("Survival Probability")
    plt.tight_layout()
    plt.savefig("outputs/survival_probability.png")
    plt.close()

    # Water consumption trend
    plt.figure(figsize=(10, 6))
    plt.plot(df["day"], df["water_consumption"])
    plt.title("Water Consumption Trend Over Mission Days")
    plt.xlabel("Day")
    plt.ylabel("Water Consumption (Liters)")
    plt.tight_layout()
    plt.savefig("outputs/water_consumption_trend.png")
    plt.close()

    # Energy consumption trend
    plt.figure(figsize=(10, 6))
    plt.plot(df["day"], df["energy_consumption"])
    plt.title("Energy Consumption Trend Over Mission Days")
    plt.xlabel("Day")
    plt.ylabel("Energy Consumption (kWh)")
    plt.tight_layout()
    plt.savefig("outputs/energy_usage_trend.png")
    plt.close()

    print("✅ Graphs generated successfully inside outputs/")

if __name__ == "__main__":
    plot_graphs()

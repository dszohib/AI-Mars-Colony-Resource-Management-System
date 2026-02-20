import os
import pandas as pd

def generate_report():
    if not os.path.exists("outputs/predictions.csv"):
        raise FileNotFoundError("❌ predictions.csv missing. Run predict_resources.py first.")

    df = pd.read_csv("outputs/predictions.csv")

    avg_survival = df["predicted_survival_probability"].mean()
    min_survival = df["predicted_survival_probability"].min()
    max_oxygen_risk = df["predicted_oxygen_risk"].max()
    max_water_risk = df["predicted_water_risk"].max()

    emergency_days = df[df["ai_action"] == "EMERGENCY_PROTOCOL"]

    report = []
    report.append("MARS COLONY AI RESOURCE MANAGEMENT - MISSION REPORT")
    report.append("=" * 90)
    report.append(f"Total Mission Days Simulated: {len(df)}")
    report.append(f"Average Survival Probability: {avg_survival:.4f}")
    report.append(f"Minimum Survival Probability: {min_survival:.4f}")
    report.append(f"Maximum Oxygen Risk Observed: {max_oxygen_risk:.2f}")
    report.append(f"Maximum Water Risk Observed: {max_water_risk:.2f}")
    report.append("=" * 90)

    report.append("\nEMERGENCY DAYS DETECTED:\n")

    if len(emergency_days) == 0:
        report.append("No emergency days detected. Mission is stable.")
    else:
        for _, row in emergency_days.head(15).iterrows():
            report.append(
                f"Day {int(row['day'])} | Survival: {row['predicted_survival_probability']:.4f} | "
                f"Oxygen Risk: {row['predicted_oxygen_risk']:.2f} | Water Risk: {row['predicted_water_risk']:.2f}"
            )

    report.append("\n" + "=" * 90)
    report.append("AI RECOMMENDATIONS")
    report.append("- Increase solar panel dust cleaning automation.")
    report.append("- Reduce water usage during high temperature days.")
    report.append("- Increase oxygen generator redundancy.")
    report.append("- Activate radiation shielding protocols when radiation spikes.")
    report.append("- Maintain minimum survival probability above 0.75.")
    report.append("=" * 90)

    os.makedirs("outputs", exist_ok=True)

    with open("outputs/mars_mission_report.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(report))

    print("✅ Mission report generated: outputs/mars_mission_report.txt")

if __name__ == "__main__":
    generate_report()

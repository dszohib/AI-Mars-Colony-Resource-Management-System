import os
import numpy as np
import pandas as pd
import random

def generate_dataset(rows=3000):
    np.random.seed(42)
    random.seed(42)

    records = []
    for day in range(rows):

        crew_size = random.randint(10, 200)

        oxygen_level = np.random.uniform(30, 100)  # %
        water_reserve = np.random.uniform(1000, 20000)  # liters
        food_reserve = np.random.uniform(500, 15000)  # kg
        solar_energy = np.random.uniform(50, 5000)  # kWh
        reactor_energy = np.random.uniform(100, 8000)  # kWh

        dust_storm_intensity = np.random.uniform(0, 1)  # 0-1
        radiation_level = np.random.uniform(0.1, 5.0)  # mSv/day
        temperature = np.random.uniform(-90, 10)  # Mars temp

        oxygen_consumption = crew_size * np.random.uniform(0.4, 0.9)
        water_consumption = crew_size * np.random.uniform(2.5, 6.0)
        food_consumption = crew_size * np.random.uniform(0.5, 1.5)

        energy_consumption = crew_size * np.random.uniform(10, 40)

        # Oxygen shortage risk
        oxygen_risk = (
            (100 - oxygen_level) * 0.6 +
            oxygen_consumption * 0.02 +
            dust_storm_intensity * 30
        )

        # Water shortage risk
        water_risk = (
            (20000 - water_reserve) * 0.002 +
            water_consumption * 0.01 +
            temperature * -0.05
        )

        # Survival probability (0-1)
        survival_prob = 1.0
        survival_prob -= oxygen_risk * 0.004
        survival_prob -= water_risk * 0.003
        survival_prob -= radiation_level * 0.05
        survival_prob -= dust_storm_intensity * 0.2

        survival_prob = max(0.0, min(1.0, survival_prob))

        records.append({
            "day": day + 1,
            "crew_size": crew_size,
            "oxygen_level": round(oxygen_level, 3),
            "water_reserve": round(water_reserve, 3),
            "food_reserve": round(food_reserve, 3),
            "solar_energy": round(solar_energy, 3),
            "reactor_energy": round(reactor_energy, 3),
            "dust_storm_intensity": round(dust_storm_intensity, 4),
            "radiation_level": round(radiation_level, 4),
            "temperature": round(temperature, 3),
            "oxygen_consumption": round(oxygen_consumption, 3),
            "water_consumption": round(water_consumption, 3),
            "food_consumption": round(food_consumption, 3),
            "energy_consumption": round(energy_consumption, 3),
            "oxygen_risk_score": round(oxygen_risk, 3),
            "water_risk_score": round(water_risk, 3),
            "survival_probability": round(survival_prob, 4)
        })

    df = pd.DataFrame(records)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/mars_colony_data.csv", index=False)

    print("✅ Dataset generated: data/mars_colony_data.csv")

if __name__ == "__main__":
    generate_dataset()

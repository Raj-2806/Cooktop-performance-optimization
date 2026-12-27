"""Find unusual cooktop readings in simulated sensor data."""
import matplotlib

matplotlib.use("Agg")  # save the chart to a file without opening a window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

FEATURES = ["power_w", "temperature_c", "gas_ppm"]


def make_sample_data(minutes=600, seed=42):
    """Create test readings and add a few faults on purpose."""
    rng = np.random.default_rng(seed)
    data = pd.DataFrame({
        "minute": np.arange(minutes),
        "power_w": rng.normal(1500, 80, minutes),
        "temperature_c": rng.normal(180, 8, minutes),
        "gas_ppm": rng.normal(200, 20, minutes),
    })
    data.loc[100:104, "temperature_c"] += 90   # overheating
    data.loc[300:304, "gas_ppm"] += 500        # gas leak
    data.loc[450:454, "power_w"] += 900        # power spike
    return data.round(1)


def find_anomalies(data):
    """Add an 'anomaly' column using an Isolation Forest."""
    model = IsolationForest(contamination=0.025, random_state=42)
    result = data.copy()
    result["anomaly"] = model.fit_predict(data[FEATURES]) == -1
    return result


def energy_kwh(data):
    """Each row is one minute of power use."""
    return data["power_w"].sum() / 60 / 1000


def save_chart(data, path="chart.png"):
    fig, axes = plt.subplots(len(FEATURES), 1, figsize=(10, 8), sharex=True)
    unusual = data[data["anomaly"]]
    for axis, name in zip(axes, FEATURES):
        axis.plot(data["minute"], data[name], linewidth=0.8)
        axis.scatter(unusual["minute"], unusual[name], color="red", s=15)
        axis.set_ylabel(name)
    axes[-1].set_xlabel("minute")
    fig.suptitle("Cooktop readings (red = unusual)")
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def main():
    result = find_anomalies(make_sample_data())
    result.to_csv("results.csv", index=False)
    save_chart(result)
    print(f"Energy used: {energy_kwh(result):.2f} kWh")
    print(f"Unusual readings: {int(result['anomaly'].sum())}")
    print("Saved results.csv and chart.png")


if __name__ == "__main__":
    main()

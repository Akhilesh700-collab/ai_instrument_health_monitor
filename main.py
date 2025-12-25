import sys
import os
import csv

sys.path.append(os.path.join(os.path.dirname(__file__), "agents"))
sys.path.append(os.path.join(os.path.dirname(__file__), "automation"))

from health_agent import health_status
from alert_engine import trigger_alert
from ml_anomaly_agent import detect_anomalies


def read_latest_data():
    with open("data/sensor_data.csv", "r") as file:
        rows = list(csv.reader(file))
        return rows[-1]


def main():
    print("\nAI Instrument Health Monitoring Started (ML Enabled)...\n")

    temp, pressure, flow = map(float, read_latest_data())
    status, score = health_status(temp, pressure, flow)

    is_anomaly, latest = detect_anomalies()

    print(f"Temperature: {temp}")
    print(f"Pressure: {pressure}")
    print(f"Flow: {flow}")
    print(f"Health Status: {status}")
    print(f"Health Score: {score}%")

    if is_anomaly:
        print("🤖 ML Alert: Anomalous behavior detected")
        trigger_alert("FAULT")
    else:
        trigger_alert(status)


if __name__ == "__main__":
    main()

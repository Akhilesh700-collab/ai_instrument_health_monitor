import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(csv_path="data/sensor_data.csv"):
    df = pd.read_csv(csv_path, header=None)
    df.columns = ["temperature", "pressure", "flow"]

    model = IsolationForest(contamination=0.1, random_state=42)
    model.fit(df)

    predictions = model.predict(df)
    df["anomaly"] = predictions

    latest = df.iloc[-1]
    is_anomaly = latest["anomaly"] == -1

    return is_anomaly, latest.to_dict()

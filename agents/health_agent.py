from anomaly_agent import detect_anomaly

def health_status(temp, pressure, flow):
    faults = []

    if detect_anomaly(temp, 20, 80):
        faults.append("Temperature")

    if detect_anomaly(pressure, 1, 4):
        faults.append("Pressure")

    if detect_anomaly(flow, 15, 45):
        faults.append("Flow")

    if not faults:
        return "NORMAL", 95
    elif len(faults) == 1:
        return "WARNING", 70
    else:
        return "FAULT", 40

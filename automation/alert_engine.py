def trigger_alert(status):
    if status == "FAULT":
        print("🚨 ALERT: Immediate Maintenance Required!")
    elif status == "WARNING":
        print("⚠️ Warning: Sensor Drift Detected")
    else:
        print("✅ System Operating Normally")

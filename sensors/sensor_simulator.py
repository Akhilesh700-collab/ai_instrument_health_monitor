import random
import csv
import time

def generate_sensor_data():
    temperature = round(random.uniform(25, 90), 2)
    pressure = round(random.uniform(1.0, 5.0), 2)
    flow = round(random.uniform(10, 50), 2)
    return temperature, pressure, flow

def write_data():
    with open("data/sensor_data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        while True:
            data = generate_sensor_data()
            writer.writerow(data)
            print("Sensor Data:", data)
            time.sleep(2)

if __name__ == "__main__":
    write_data()

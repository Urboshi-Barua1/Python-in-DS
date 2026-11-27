readings = [21.5, None, 24.0, 31.2, -4.0, 28.5, None, 35.1]

valid_readings = []
alerts = []

for reading in readings:
    if reading is None:
        continue
    
    if reading >= 0 and reading <= 50:
        valid_readings.append(reading)
        if reading > 30:
            alerts.append(reading)
    else:
        continue

average = sum(valid_readings)/len(valid_readings)

print("Clean readings:", valid_readings)
print(f"Average: {average:.2f}")
print("Alerts:", alerts)
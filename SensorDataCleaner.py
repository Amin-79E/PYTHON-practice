readings = [215, 243, -999, 280, 316, 339, -999, 262, 305]
average_temperature = 28.0


def analyze_temperatures(readings, average):
    valid_readings = list(filter(lambda reading: reading != -999, readings))
    print(valid_readings)


analyze_temperatures(readings, average_temperature)

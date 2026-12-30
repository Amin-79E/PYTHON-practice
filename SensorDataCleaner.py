readings = [215, 243, -999, 280, 316, 339, -999, 262, 305]
average_temperature = 28.0


def analyze_temperatures(readings, average):
    valid_readings = list(filter(lambda reading: reading != -999, readings))
    temperatures = list(map(lambda reading: reading / 10, valid_readings))
    differences = [round(temperature - average, 1) for temperature in temperatures]

    difference_labels = [f'+{difference} °C' for difference in differences if difference > 0 ]  
    print(difference_labels)


analyze_temperatures(readings, average_temperature)

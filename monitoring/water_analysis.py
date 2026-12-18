
def analyze_water_reading(reading, minimum_temperature, maximum_temperature):

    temperature = float(reading.temperature)

    if minimum_temperature >= maximum_temperature:
        raise ValueError("Minimum temperature must be lower than maximum temperature.")

    if temperature < minimum_temperature or temperature > maximum_temperature:
        status = "YELLOW"
        message = "Water temperature is outside the configured range."

    else:
        status = "GREEN"
        message = "Water temperature is within the configured range."

    return {
        "temperature": temperature,
        "status": status,
        "message": message
    }

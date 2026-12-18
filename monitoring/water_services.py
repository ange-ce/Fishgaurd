from .water_analysis import analyze_water_reading
from .models import Alert


def process_water_reading(reading, minimum_temperature, maximum_temperature):

    analysis = analyze_water_reading(
        reading,
        minimum_temperature,
        maximum_temperature
    )

    Alert.objects.create(
        site=reading.sensor.site,
        status=analysis["status"],
        message=analysis["message"]
    )

    return analysis
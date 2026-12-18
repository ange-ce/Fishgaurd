
from .analysis import analyze_fish_reading
from .alerts import generate_alert
from.models import Alert


def process_fish_reading(reading):

    # Analyze the fish population
    analysis = analyze_fish_reading(reading)

    # Generate an alert using the analysis
    alert = generate_alert(
        analysis["adult_percentage"],
        analysis["juvenile_percentage"]
    )

    # Combine the results
    result = {
        **analysis,
        "alert_status": alert["status"],
        "alert_message": alert["message"]
    }

      # Save the alert in the database
    Alert.objects.create(
        site=reading.sensor.site,
        status=alert["status"],
        message=alert["message"]
    )

    # Combine the results
    result = {
        **analysis,
        "alert_status": alert["status"],
        "alert_message": alert["message"]
    }
    return result

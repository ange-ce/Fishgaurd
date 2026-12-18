
def generate_alert(adult_percentage, juvenile_percentage):

    if adult_percentage < 20:
        return {
            "status": "RED",
            "message": "Critical: Adult fish proportion is low."
        }

    elif adult_percentage < 40:
        return {
            "status": "YELLOW",
            "message": "Warning: Monitor the fish population."
        }

    else:
        return {
            "status": "GREEN",
            "message": "No alert from this sample's adult proportion."
        }

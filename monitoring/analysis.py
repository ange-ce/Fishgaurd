
def analyze_fish_reading(reading):
    adult_count = reading.adult_count
    juvenile_count = reading.juvenile_count

    total_fish = adult_count + juvenile_count

    if total_fish == 0:
        adult_percentage = 0
        juvenile_percentage = 0
    else:
        adult_percentage = (adult_count / total_fish) * 100
        juvenile_percentage = (juvenile_count / total_fish) * 100

    return {
        "total_fish": total_fish,
        "adult_percentage": round(adult_percentage, 2),
        "juvenile_percentage": round(juvenile_percentage, 2),
    }

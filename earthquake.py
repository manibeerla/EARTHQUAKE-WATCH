
def get_status(magnitude):

    if magnitude < 2.0:
        return "Minor"

    elif magnitude < 4.0:
        return "Light"

    elif magnitude < 6.0:
        return "Moderate"

    elif magnitude < 7.0:
        return "Strong"

    else:
        return "Major"


def create_report(location, magnitude, depth):

    return {
        "Location": location,
        "Magnitude": magnitude,
        "Depth": depth,
        "Status": get_status(magnitude)
    }

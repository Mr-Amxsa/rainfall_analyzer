import csv
import sys
import json
import urllib.request
from geopy.geocoders import Nominatim 


def fetch_data(city, filename):
    geolocator = Nominatim(user_agent="rainfall_analyzer")
    try:
        location = geolocator.geocode(f"{city}, Lagos, Nigeria", country_codes="ng")
        if location == None or "Lagos" not in location.address:
            raise ValueError(f"{city} not found in Lagos")
        LAT = round(location.latitude, 4)
        LON = round(location.longitude, 4)
    except Exception as error:
        sys.exit(f"An error ocurred: {error}")

    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={LAT}&longitude={LON}"
        "&start_date=2025-01-01&end_date=2025-12-31"
        "&daily=precipitation_sum&timezone=Africa%2FLagos"
    )

    with urllib.request.urlopen(url) as response:
        data = json.load(response)["daily"]

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date", "rainfall_mm"])
        for day, rain in zip(data["time"], data["precipitation_sum"]):
            writer.writerow([day, rain if rain is not None else ""])

    return city.capitalize()
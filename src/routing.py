# Initially this is going to be a CLI tool that calculates the distance between two points. I feel like that's the best way to start.

import requests
import os

from dotenv import load_dotenv
load_dotenv()

def get_coords(address):
    url = "https://photon.komoot.io/api/"

    params = {
            "q": address + ", Canmore, Alberta, Canada",
            "limit": 1
            }

    headers = {
            "User-Agent": "DriveTracker/1.0 ethanshangyilin@protonmail.com"
            }

    response = requests.get(url, params=params, headers=headers, timeout=10)
    response.raise_for_status()

    data = response.json()

    print(data["features"][0]["properties"])
    print(data["features"][0]["geometry"]["coordinates"])

    if not data["features"]:
        return None

    coordinates = data["features"][0]["geometry"]["coordinates"]

    longitude = coordinates[0]
    latitude = coordinates[1]
    return latitude, longitude

def calculate_distance(address1, address2):
    location1 = get_coords(address1)
    location2 = get_coords(address2)

    api_link = "https://api.heigit.org/openrouteservice/v2/directions/driving-car"
    api_key = str(os.environ.get("API_KEY"))

    url = api_link + "?api_key=" + api_key + "&start=" + str(location1[1]) + "," + str(location1[0]) + "&end=" + str(location2[1]) + "," + str(location2[0])

    result = requests.get(url)

    distance_km = result.json()["features"][0]["properties"]["summary"]["distance"] / 1000

    print(f"Distance: {distance_km:.2f} km")
    return round(distance_km, 2)

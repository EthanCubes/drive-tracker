# Initially this is going to be a CLI tool that calculates the distance between two points. I feel like that's the best way to start.

import requests
import os

from dotenv import load_dotenv
load_dotenv()

# Temporary locations to test if the API works
location1 = (51.049516, -115.318227) # Our Lady of the Snows Catholic Academy in Canmore
location2 = (51.088941, -115.351506) # Front of Elevation Place in Canmore

api_link = "https://api.heigit.org/openrouteservice/v2/directions/driving-car"
api_key = str(os.environ.get("API_KEY"))

url = api_link + "?api_key=" + api_key + "&start=" + str(location1[1]) + "," + str(location1[0]) + "&end=" + str(location2[1]) + "," + str(location2[0])

result = requests.get(url)

distance_km = result.json()["features"][0]["properties"]["summary"]["distance"] / 1000

print(f"Distance: {distance_km:.2f} km")

'''
# To Do
- Fix location data by obtaining an API key
- Find way to use the API without leaking it to the wider internet
- Create a functional GUI with tkinter
- Add a input system to plug in custom locations
- Save data to a CSV file
'''

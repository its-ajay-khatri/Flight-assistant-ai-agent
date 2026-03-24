# app/tools/aviationstack_api.py

import requests
from config import AVIATIONSTACK_API_KEY

BASE_URL = "http://api.aviationstack.com/v1/flights"

def fetch_flights(origin, destination, date=None):

    params = {
        "access_key": AVIATIONSTACK_API_KEY,
        "dep_iata": origin,
        "arr_iata": destination,
        "limit": 10
    }

    # Add date if available
    if date:
        params["flight_date"] = date  # YYYY-MM-DD

    # print("params----------->", params)
    response = requests.get(BASE_URL, params=params)
    # print("response json------------->", response.json())
    return response.json()
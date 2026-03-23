# app/tools/aviationstack_api.py

import requests
from config import AVIATIONSTACK_API_KEY

BASE_URL = "http://api.aviationstack.com/v1/flights"

def fetch_flights(origin, destination):
    params = {
        "access_key": AVIATIONSTACK_API_KEY,
        "dep_iata": origin,
        "arr_iata": destination,
        "limit": 10
    }

    response = requests.get(BASE_URL, params=params)
    return response.json()
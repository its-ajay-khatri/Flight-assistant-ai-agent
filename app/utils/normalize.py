# app/utils/normalize.py
# Raw API data is messy — normalize before agents use it

# app/utils/normalize.py

import random
from datetime import datetime

def normalize_flights(api_response):
    flights = []

    for item in api_response.get("data", []):

        departure = item.get("departure", {})
        arrival = item.get("arrival", {})

        dep_time = departure.get("scheduled")
        arr_time = arrival.get("scheduled")

        if not dep_time or not arr_time:
            continue

        duration = calculate_duration(dep_time, arr_time)

        # 🚨 Aviationstack doesn't give price → simulate
        price = estimate_price(duration)

        flights.append({
            "id": item.get("flight", {}).get("iata", "NA"),
            "price": price,
            "duration": duration,
            "departure": dep_time,
            "arrival": arr_time
        })

    return flights


def calculate_duration(dep, arr):
    fmt = "%Y-%m-%dT%H:%M:%S%z"
    d1 = datetime.strptime(dep, fmt)
    d2 = datetime.strptime(arr, fmt)

    return int((d2 - d1).total_seconds() / 60)


def estimate_price(duration):
    base = 3000
    return base + (duration * 5) + random.randint(200, 1000)
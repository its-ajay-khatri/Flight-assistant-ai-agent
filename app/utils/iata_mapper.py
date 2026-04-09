# CITY_TO_IATA = {
#     "jaipur": "JAI",
#     "mumbai": "BOM",
#     "delhi": "DEL",
#     "bangalore": "BLR",
#     "hyderabad": "HYD"
# }

# def get_iata(city):
#     if not city:
#         return None
#     return CITY_TO_IATA.get(city.lower())

import json
import os

# ✅ Load JSON file
BASE_DIR = os.path.dirname(__file__)
# print("basepath", BASE_DIR)
FILE_PATH = os.path.join(BASE_DIR, "iata-airport_codes.json")

with open(FILE_PATH, "r", encoding="utf-8") as f:
    AIRPORT_DATA = json.load(f)

# ✅ Build mapping (city → [IATA codes])
CITY_TO_IATA = {}

for airport in AIRPORT_DATA:
    city = airport.get("municipality")
    code = airport.get("iata_code")

    if city and code:
        key = city.lower().strip()
        CITY_TO_IATA.setdefault(key, []).append(code)


# ✅ Main function
def get_iata(city):
    if not city:
        return None

    city = city.lower().strip()

    # ✅ Exact match
    if city in CITY_TO_IATA:
        return CITY_TO_IATA[city][0]

    # ✅ Partial match (fallback)
    for key in CITY_TO_IATA:
        if city in key:
            return CITY_TO_IATA[key][0]

    return None
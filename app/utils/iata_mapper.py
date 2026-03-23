CITY_TO_IATA = {
    "jaipur": "JAI",
    "mumbai": "BOM",
    "delhi": "DEL",
    "bangalore": "BLR",
    "hyderabad": "HYD"
}

def get_iata(city):
    if not city:
        return None
    return CITY_TO_IATA.get(city.lower())
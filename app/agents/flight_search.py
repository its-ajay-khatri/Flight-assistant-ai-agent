# app/agents/flight_search.py

from tools.aviationstack_api import fetch_flights
from tools.redis_cache import get_cache, set_cache
from utils.normalize import normalize_flights


def flight_search_agent(state):
    key = f"{state['origin']}-{state['destination']}"

    cached = get_cache(key)
    if cached:
        state["flights"] = cached
        return state

    raw = fetch_flights(
        state["origin"],
        state["destination"]
    )

    flights = normalize_flights(raw)

    set_cache(key, flights)

    state["flights"] = flights
    return state
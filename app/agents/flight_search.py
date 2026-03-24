# app/agents/flight_search.py

from tools.aviationstack_api import fetch_flights
from tools.redis_cache import get_cache, set_cache
from utils.normalize import normalize_flights
from datetime import date


def flight_search_agent(state):
    # print("state----------->", state)
    # print("DATE PASSED:", state.get("date"))
    key = f"{state['origin']}-{state['destination']}"

    today = str(date.today())

    if state.get("date") and state["date"] != today:
        state["note"] = "future_date"

    cached = get_cache(key)
    if cached:
        state["flights"] = cached
        return state

    raw = fetch_flights(
        state["origin"],
        state["destination"],
        state.get("date")   # pass date
    )

    flights = normalize_flights(raw)

    set_cache(key, flights)

    state["flights"] = flights
    return state
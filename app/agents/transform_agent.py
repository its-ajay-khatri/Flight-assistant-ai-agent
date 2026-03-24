from utils.iata_mapper import get_iata

def transform_agent(state):
    parsed = state.get("parsed", {})

    origin_city = parsed.get("origin")
    dest_city = parsed.get("destination")

    state["origin"] = get_iata(origin_city)
    state["destination"] = get_iata(dest_city)
    state["preference"] = parsed.get("preference", "cheapest")

    state["date"] = parsed.get("date")

     #  VALIDATION HERE
    if not state["origin"] or not state["destination"]:
        state["final_text"] = "Sorry, I couldn't identify the cities."
        state["final"] = None
        return state  # ⚠️ early return

    return state
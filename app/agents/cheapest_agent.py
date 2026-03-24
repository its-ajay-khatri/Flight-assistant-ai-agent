
def cheapest_agent(state):
    flights = state.get("flights", [])

    # Handle empty case
    if not flights:
        state["cheapest"] = None
        state["error"] = "No flights found"
        return state

    state["cheapest"] = min(flights, key=lambda x: x["price"])
    return state
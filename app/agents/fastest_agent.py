def fastest_agent(state):
    flights = state.get("flights", [])

    if not flights:
        state["fastest"] = None
        return state

    state["fastest"] = min(flights, key=lambda x: x["duration"])
    return state
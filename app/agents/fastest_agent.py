def fastest_agent(state):
    state["fastest"] = min(state["flights"], key=lambda x: x["duration"])
    return state

def cheapest_agent(state):
    state["cheapest"] = min(state["flights"], key=lambda x: x["price"])
    return state
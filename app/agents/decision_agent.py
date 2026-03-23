# app/agents/decision_agent.py
# Decision Agent (Hybrid Logic)

def decision_agent(state):
    pref = state.get("preference", "cheapest")

    if pref == "cheapest":
        state["final"] = state["cheapest"]

    elif pref == "fastest":
        state["final"] = state["fastest"]

    else:
        def score(f):
            return f["price"] * 0.6 + f["duration"] * 0.4

        state["final"] = min(state["flights"], key=score)

    return state
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# ✅ Local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.3
)


greeting_prompt = ChatPromptTemplate.from_template("""
You are a friendly flight assistant.

Respond naturally to the user's greeting.

Also guide them to ask flight-related queries.

Keep it short and helpful.

User:
{query}
""")

thanks_prompt = ChatPromptTemplate.from_template("""
You are a polite flight assistant.

Respond to the user's gratitude message naturally.

Keep it short.

User:
{query}
""")

# out of scope prompt
restricted_prompt = ChatPromptTemplate.from_template("""
You are a flight assistant.

The user asked something unrelated to flights.

Politely respond that you can only help with:
- flight search
- cheapest or fastest flights

Also guide them with an example.

Keep it natural and short.

User:
{query}
""")

prompt = ChatPromptTemplate.from_template("""
You are a helpful flight assistant.

Convert the structured flight data into a natural, user-friendly sentence.'
Do NOT add:
- prefixes like "Here is..."

Do Add:
- Price
- Duration
- Departure
- Arrival

Flight Details:
- Flight ID: {id}
- Price: ₹{price}
- Duration: {duration} minutes
- Departure: {departure}
- Arrival: {arrival}

Keep it concise and clear.
""")

def llm_formatter_agent(state):
    llm = ChatOllama(model="llama3.2:3b", temperature=0.6)

    intent = state.get("intent")
    query = state.get("query")

    # ✅ Greeting
    if intent == "greeting":
        chain = greeting_prompt | llm
        response = chain.invoke({"query": query})

        state["final_text"] = response.content.strip()
        state["final"] = None
        return state

    # ✅ Thank You
    if intent == "thanks":
        chain = thanks_prompt | llm
        response = chain.invoke({"query": query})

        state["final_text"] = response.content.strip()
        state["final"] = None
        return state

    # ✅ Out of scope
    if intent == "out_of_scope":
        chain = restricted_prompt | llm
        response = chain.invoke({"query": query})

        state["final_text"] = response.content.strip()
        state["final"] = None
        return state

    # ✅ Flight flow
    if not state.get("final"):
        state["final_text"] = "No flights found for this route or date. Try a different date."
        state["final"] = None
        return state

    chain = prompt | llm

    response = chain.invoke({
        "id": state["final"]["id"],
        "price": state["final"]["price"],
        "duration": state["final"]["duration"],
        "departure": state["final"]["departure"],
        "arrival": state["final"]["arrival"]
    })

    if state.get("note") == "future_date":
        prefix = "Note: Future flight data may be limited. Showing latest available flights.\n\n"
    else:
        prefix = ""

    state["final_text"] = prefix + response.content.strip()
    return state
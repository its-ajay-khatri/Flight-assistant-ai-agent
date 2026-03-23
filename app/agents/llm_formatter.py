from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# ✅ Local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.3
)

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
    flight = state["final"]

    chain = prompt | llm

    response = chain.invoke({
        "id": flight["id"],
        "price": flight["price"],
        "duration": flight["duration"],
        "departure": flight["departure"],
        "arrival": flight["arrival"]
    })

    state["final_text"] = response.content
    return state
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="llama3.2:3b", temperature=0)

prompt = ChatPromptTemplate.from_template("""
You are an intent classifier for a flight assistant.

Classify the user query into ONE of these:

1. greeting → user is greeting (hi, hello, etc.)
2. flight_search → asking about flights, travel, cheapest, fastest, routes, dates
3. out_of_scope → anything unrelated to flights

Rules:
- Be strict: only flight-related queries → flight_search
- Greetings ONLY if it's clearly a greeting
- Everything else → out_of_scope

Return ONLY one word:
greeting OR flight_search OR out_of_scope

Query:
{query}
""")

def router_agent(state):
    query = state["query"]

    # ✅ Fast rule (optional)
    if len(query.split()) <= 2:
        if query.lower() in ["hi", "hello", "hey"]:
            state["intent"] = "greeting"
            return state

    # ✅ LLM classification
    chain = prompt | llm
    response = chain.invoke({"query": query})

    intent = response.content.strip().lower()

    # ✅ sanitize
    if "flight" in intent:
        intent = "flight_search"
    elif "greeting" in intent:
        intent = "greeting"
    else:
        intent = "out_of_scope"

    state["intent"] = intent
    return state
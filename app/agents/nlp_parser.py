from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
import json

llm = ChatOllama(model="llama3.2:3b", temperature=0)

prompt = ChatPromptTemplate.from_template("""
Extract structured data from user query.

Return ONLY JSON. No explanation.

Fields:
- origin (city)
- destination (city)
- preference (cheapest | fastest | balanced)

Examples:
Query: cheapest flight from Jaipur to Mumbai
Output: {{"origin": "Jaipur", "destination": "Mumbai", "preference": "cheapest"}}

Query: fastest flight Delhi to Bangalore
Output: {{"origin": "Delhi", "destination": "Bangalore", "preference": "fastest"}}

User Query:
{query}
""")

def nlp_parser_agent(state):
    query = state["query"]

    chain = prompt | llm
    response = chain.invoke({"query": query})

    try:
        parsed = json.loads(response.content)
    except:
        parsed = {}

    #  VALIDATION HERE
    if not parsed:
        raise ValueError("Could not understand query")

    state["parsed"] = parsed
    return state
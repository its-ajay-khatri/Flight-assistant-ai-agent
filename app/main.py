# app/main.py

from fastapi import FastAPI
from graph.flight_graph import build_graph
from dotenv import load_dotenv
load_dotenv()
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
graph = build_graph()



#for CORS error
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/search")
def search_flights(req: dict):
    result = graph.invoke({
        "origin": req["origin"],
        "destination": req["destination"],
        "date": req["date"],
        "preference": req.get("preference", "cheapest")
    })

    # return result["final"]

    return {
        "structured": result["final"],
        "message": result["final_text"]
    }

#API for phase 2 chat
@app.post("/chat")
def chat(req: dict):
    result = graph.invoke({
        "query": req["message"]
    })

    # return {
    #     "message": result["final_text"],
    #     "data": result["final"]
    # }

    return {
        "message": result.get("final_text"),
        "data": result.get("final")  # ✅ safe access
    }
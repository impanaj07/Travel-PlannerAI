from flask import Flask, request, jsonify
from dotenv import load_dotenv

from core.memory import Memory
from agents.user_pref_agent import run as pref_agent
from agents.transport_agent import run as transport_agent
from agents.accommodation_agent import run as stay_agent
from agents.activity_agent import run as activity_agent
from agents.itinerary_agent import run as itinerary_agent
from core.schemas import PlanResponse

load_dotenv()
app = Flask(__name__)

@app.post("/plan_trip")
def plan_trip():
    data = request.get_json(force=True) or {}
    memory = Memory()

    # Sequential agent flow (no CrewAI)
    prefs = pref_agent(data)
    memory.save("preferences", prefs)

    transport = transport_agent(prefs)
    stay = stay_agent(prefs)
    acts = activity_agent(prefs)
    itin = itinerary_agent(transport, stay, acts, prefs)

    result = PlanResponse(
        preferences={"raw": prefs},
        transport=transport,
        accommodation=stay,
        activities=acts,
        itinerary=itin
    )
    return jsonify(result.model_dump())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)

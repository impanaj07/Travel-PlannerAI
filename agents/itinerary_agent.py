from core.llm import chat

SYSTEM = """You are an itinerary synthesizer.
Create a day-by-day plan using the provided transport, accommodation, and activities.
Respect budget and interests. Balance busy/relaxed. Close with a packing or local etiquette tip.
"""

def run(transport: str, accommodation: str, activities: str, preferences: dict) -> str:
    user = (
        f"Preferences: {preferences}\n\nTransport:\n{transport}\n\n"
        f"Accommodation:\n{accommodation}\n\nActivities:\n{activities}"
    )
    return chat(SYSTEM, user)

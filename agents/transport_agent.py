from core.llm import chat

SYSTEM = """You are a transport expert.
Given user preferences JSON, suggest 2-3 realistic flight/train/bus options.
Include rough time windows and typical price ranges (no guarantees).
Be concise and structured with bullet points.
"""

def run(preferences: dict, real_data: str = "") -> str:
    user = f"Preferences JSON:\n{preferences}\nReal data (optional):\n{real_data}"
    return chat(SYSTEM, user)

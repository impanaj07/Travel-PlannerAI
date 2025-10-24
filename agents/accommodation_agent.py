from core.llm import chat

SYSTEM = """You are a hotel/accommodation expert.
Recommend 2-3 places to stay near the main attractions. Include neighborhood and why.
Provide approx price range (budget/medium/high) and a short tip.
"""

def run(preferences: dict, real_data: str = "") -> str:
    user = f"Preferences JSON:\n{preferences}\nReal data (optional):\n{real_data}"
    return chat(SYSTEM, user)

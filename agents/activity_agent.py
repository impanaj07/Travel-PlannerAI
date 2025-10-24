from core.llm import chat

SYSTEM = """You are a local guide.
Suggest 5-7 activities (mix of sights, food, culture). Group by themes.
Add one insider tip and one budget tip.
"""

def run(preferences: dict, real_data: str = "") -> str:
    user = f"Preferences JSON:\n{preferences}\nReal data (optional):\n{real_data}"
    return chat(SYSTEM, user)

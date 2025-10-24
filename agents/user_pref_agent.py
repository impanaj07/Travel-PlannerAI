from core.llm import chat
from core.schemas import Preferences

SYSTEM = """You are a travel intake assistant.
Return a STRICT JSON with keys: city, days, budget, interests, start_date, origin_city.
Infer missing fields conservatively. Keep values concise.
"""

def run(raw_input: dict) -> dict:
    user = (
        f"City: {raw_input.get('city')} | Days: {raw_input.get('days')} | "
        f"Budget: {raw_input.get('budget')} | Interests: {raw_input.get('interests')} | "
        f"Start: {raw_input.get('start_date')} | Origin: {raw_input.get('origin_city')}"
    )
    out = chat(SYSTEM, user)
    try:
        data = Preferences.model_validate_json(out).model_dump()
    except Exception:
        data = {"raw": out}
    return data

import os, requests

API_BASE = os.getenv("TRAVEL_API_BASE", "")
API_KEY = os.getenv("TRAVEL_API_KEY", "")

def fetch_transport_stub(city_from: str, city_to: str, start_date: str | None) -> str:
    """Return empty string unless you connect a real API.
    Replace this stub with a real integration when you have keys.
    """
    if not API_BASE or not API_KEY:
        return ""  # LLM-only mode
    try:
        r = requests.get(
            f"{API_BASE}/transport",
            params={"from": city_from, "to": city_to, "date": start_date},
            headers={"Authorization": f"Bearer {API_KEY}"}, timeout=12
        )
        r.raise_for_status()
        return r.text[:3000]
    except Exception:
        return ""

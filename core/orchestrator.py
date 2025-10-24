from crewai import Agent, Task, Crew
from core.llm import MODEL, client
from core.memory import Memory
from integrations.travel_api import fetch_transport_stub

# A tiny wrapper so CrewAI can call our OpenAI client cleanly
def llm_call(messages, temperature=0.6):
    resp = client.chat.completions.create(model=MODEL, temperature=temperature, messages=messages)
    return resp.choices[0].message.content

def build_crew(memory: Memory) -> Crew:
    # Define agents
    preference_agent = Agent(
        role="User Preference Agent",
        goal="Normalize user inputs into a clean JSON schema.",
        backstory="Expert at extracting structured info from messy requests.",
        llm=llm_call
    )
    transport_agent = Agent(
        role="Transport Agent",
        goal="Propose 2-3 transport options aligned with constraints.",
        backstory="Knows airlines, trains, and budget tradeoffs.",
        llm=llm_call
    )
    stay_agent = Agent(
        role="Accommodation Agent",
        goal="Recommend 2-3 places to stay with rationale.",
        backstory="Understands neighborhoods and budgets.",
        llm=llm_call
    )
    activity_agent = Agent(
        role="Activity Agent",
        goal="Curate must-do experiences and food spots.",
        backstory="Local expert for authentic picks.",
        llm=llm_call
    )
    itinerary_agent = Agent(
        role="Itinerary Agent",
        goal="Synthesize a balanced day-wise itinerary.",
        backstory="Seasoned planner balancing pace and interests.",
        llm=llm_call
    )

    # ---- Task inputs are pulled from memory so they can chain naturally ----
    def t_preferences(_):
        return memory.get("raw_user_input")

    def t_transport(_):
        prefs = memory.get("preferences")
        if isinstance(prefs, str):
            # If it's a string JSON, just keep as-is
            prefs_text = prefs
        else:
            prefs_text = str(prefs)
        real = ""
        try:
            if isinstance(prefs, dict):
                real = fetch_transport_stub(
                    prefs.get("origin_city", ""),
                    prefs.get("city", ""),
                    prefs.get("start_date")
                )
        except Exception:
            real = ""
        return f"Extracted Preferences JSON or text:\n{prefs_text}\n\nRealData (optional):\n{real}"

    def t_stay(_):
        return f"Preferences:\n{memory.get('preferences')}"

    def t_activities(_):
        return f"Preferences:\n{memory.get('preferences')}"

    def t_itinerary(_):
        return (
            f"Preferences:\n{memory.get('preferences')}\n\n"
            f"Transport:\n{memory.get('transport')}\n\n"
            f"Accommodation:\n{memory.get('accommodation')}\n\n"
            f"Activities:\n{memory.get('activities')}"
        )

    # ---- CrewAI Tasks ----
    task_prefs = Task(
        description=(
            "Extract structured preferences JSON with keys: "
            "city, days, budget, interests, start_date, origin_city. "
            "If info is missing, infer conservatively. Return strict JSON."
        ),
        agent=preference_agent,
        callback=lambda o: memory.save("preferences", o)
    )
    task_prefs.input = t_preferences

    task_transport = Task(
        description="Suggest 2–3 realistic transport options (flight/train/bus) with time windows & approx prices.",
        agent=transport_agent,
        callback=lambda o: memory.save("transport", o)
    )
    task_transport.input = t_transport
    task_transport.depends_on = [task_prefs]

    task_stay = Task(
        description="Recommend 2–3 accommodations with neighborhood, rationale, and price range.",
        agent=stay_agent,
        callback=lambda o: memory.save("accommodation", o)
    )
    task_stay.input = t_stay
    task_stay.depends_on = [task_prefs]

    task_acts = Task(
        description="Curate 5–7 activities (sights, food, culture), include one insider tip and one budget tip.",
        agent=activity_agent,
        callback=lambda o: memory.save("activities", o)
    )
    task_acts.input = t_activities
    task_acts.depends_on = [task_prefs]

    task_itin = Task(
        description="Compose a balanced day-by-day itinerary using transport, stay, and activities.",
        agent=itinerary_agent,
        callback=lambda o: memory.save("itinerary", o)
    )
    task_itin.input = t_itinerary
    task_itin.depends_on = [task_transport, task_stay, task_acts]

    return Crew(
        agents=[preference_agent, transport_agent, stay_agent, activity_agent, itinerary_agent],
        tasks=[task_prefs, task_transport, task_stay, task_acts, task_itin]
    )

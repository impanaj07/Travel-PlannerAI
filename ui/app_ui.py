import streamlit as st
import requests

st.set_page_config(page_title="GenAI Multi-Agent Travel Planner", page_icon="🌍")

st.title("🌍 GenAI Multi-Agent Travel Planner (Advanced)")
col1, col2 = st.columns(2)
with col1:
    city = st.text_input("Destination City", "Tokyo")
    days = st.number_input("Days", 1, 21, 5)
    start_date = st.text_input("Start Date (YYYY-MM-DD)", "")
with col2:
    origin_city = st.text_input("Origin City", "Mumbai")
    budget = st.selectbox("Budget", ["low","medium","high"], index=1)
interests = st.multiselect("Interests", ["food","culture","beach","adventure","shopping","tech"], default=["food","tech"])

if st.button("Plan my trip"):
    payload = {
        "city": city, "days": int(days), "budget": budget,
        "interests": interests, "start_date": start_date, "origin_city": origin_city
    }
    with st.spinner("Planning..."):
        try:
            r = requests.post("http://127.0.0.1:8000/plan_trip", json=payload, timeout=180)
        except Exception as e:
            st.error(f"Request failed: {e}")
            st.stop()

    if r.ok:
        data = r.json()
        st.subheader("🧭 Itinerary")
        st.write(data.get("itinerary", ""))
        st.subheader("✈️ Transport")
        st.write(data.get("transport", ""))
        st.subheader("🏨 Accommodation")
        st.write(data.get("accommodation", ""))
        st.subheader("🎡 Activities")
        st.write(data.get("activities", ""))
    else:
        st.error(f"Error: {r.text}")

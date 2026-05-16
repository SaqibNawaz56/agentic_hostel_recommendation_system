import streamlit as st

from agents.analysis_agent import analysis_agent
from agents.recommendation_agent import recommendation_agent
from agents.search_agent import search_agent


st.set_page_config(page_title="Lahore Hostel AI Finder", layout="wide")

st.title("Lahore Hostel / Room Finder AI")

budget = st.number_input(
    "Enter your budget (PKR)",
    min_value=5000,
    max_value=100000,
    value=20000,
)
location = st.text_input("Preferred Area in Lahore", "Johar Town")

if st.button("Find Best Rooms"):
    try:
        with st.spinner("Searching hostels..."):
            rooms = search_agent(budget, location)

        with st.spinner("Analyzing listings..."):
            analyzed = analysis_agent(rooms, budget, location)

        with st.spinner("Generating recommendations..."):
            results = recommendation_agent(analyzed)
    except RuntimeError as exc:
        st.error(str(exc))
        st.stop()

    if not results:
        st.warning(
            f"No rooms found under PKR {budget:,} for {location}. "
            "Try a nearby area or higher budget."
        )
        st.stop()

    st.success("Top Recommendations Found!")

    for i, room in enumerate(results, 1):
        st.subheader(f"Option {i}")

        st.write("Title:", room["title"])
        st.write("Price:", f"PKR {room['price']:,}")
        st.write("Score:", room["total_score"])
        st.write("Price Score:", room["price_score"])
        st.write("Location Score:", room["location_score"])

        st.divider()

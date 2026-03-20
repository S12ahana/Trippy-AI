import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

# Load model
llm = Ollama(model="llama3:latest")

# Prompt template
prompt = PromptTemplate.from_template("""
You are an expert travel planner.

Create a {days}-day travel plan for {destination}.

Budget: {budget}
Travel type: {travel_type}

Provide:
1. Day-wise itinerary
2. Budget breakdown
3. Food recommendations
4. Travel tips
5. Packing suggestions

Make it detailed and practical.
""")

chain = prompt | llm

# UI
st.title("🌍 AI Trip Planner")
st.write("Plan your trip instantly using AI")

destination = st.text_input("Enter Destination")

days = st.number_input("Number of Days", min_value=1, max_value=30)

budget = st.text_input("Enter Budget")

travel_type = st.selectbox(
    "Travel Type",
    ["Solo", "Family", "Friends"]
)

if st.button("Generate Trip Plan"):

    with st.spinner("Planning your trip... ✈️"):

        response = chain.invoke({
            "destination": destination,
            "days": days,
            "budget": budget,
            "travel_type": travel_type
        })

        st.subheader("Your Travel Plan")
        st.write(response)
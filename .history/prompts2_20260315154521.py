import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

# Load model
llm = OllamaLLM(model="llama3:latest")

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
""")

chain = prompt | llm

st.title("🌍 AI Trip Planner")

destination = st.text_input("Destination")
days = st.number_input("Number of days", min_value=1)
budget = st.text_input("Budget")
travel_type = st.selectbox("Travel Type", ["Solo", "Family", "Friends"])

if st.button("Generate Plan"):

    response = chain.invoke({
        "destination": destination,
        "days": days,
        "budget": budget,
        "travel_type": travel_type
    })

    st.write(response)
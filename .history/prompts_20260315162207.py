import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

# Page settings
st.set_page_config(
    page_title="AI Trip Planner",
    page_icon="🌍",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.title {
    text-align:center;
    color:#ff4b4b;
    font-size:45px;
    font-weight:bold;
}
.subtitle {
    text-align:center;
    font-size:18px;
    color:gray;
}
.result-box {
    background-color:#ffffff;
    padding:20px;
    border-radius:10px;
    box-shadow:0px 4px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="title">🌍 AI Trip Planner</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Plan your perfect trip using AI</p>', unsafe_allow_html=True)

# Load model
@st.cache_resource
def load_model():
    return OllamaLLM(
        model="phi3",
        temperature=0.3
    )

llm = load_model()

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

# Sidebar inputs
st.sidebar.header("✈️ Trip Details")

destination = st.sidebar.text_input("📍 Destination")

days = st.sidebar.slider("📅 Number of Days", 1, 15)

budget = st.sidebar.text_input("💰 Budget")

travel_type = st.sidebar.selectbox(
    "👨‍👩‍👧 Travel Type",
    ["Solo", "Family", "Friends"]
)

generate = st.sidebar.button("🚀 Generate Plan")

# Main UI layout
col1, col2 = st.columns([1,1])

with col1:
    st.image(
        "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",
        caption="Travel the world with AI planning"
    )

with col2:
    st.write("### Why use AI Trip Planner?")
    st.write("""
    ✔ Instant trip itinerary  
    ✔ Budget planning  
    ✔ Food recommendations  
    ✔ Packing suggestions  
    ✔ Smart travel tips  
    """)

# Generate plan
if generate:

    with st.spinner("Planning your trip... ✈️"):

        response = chain.invoke({
            "destination": destination,
            "days": days,
            "budget": budget,
            "travel_type": travel_type
        })

        st.markdown("## 🗺️ Your Travel Plan")

        st.markdown(
            f'<div class="result-box">{response}</div>',
            unsafe_allow_html=True
        )
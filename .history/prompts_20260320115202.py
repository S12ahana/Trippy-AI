import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

import requests

def get_destination_image(destination):

    access_key = "kkxCdRbCgykRKN7986iOGH4TUo4kIfBgzq2I45QQrBc"

    url = f"https://api.unsplash.com/photos/random?query={destination}&client_id={access_key}"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data['urls']['regular']
    else:
        return None

    

# Page settings
st.set_page_config(
    page_title="AI Trip Planner",
    page_icon="🌍",
    layout="centered"
)

# CUSTOM CSS STYLING
st.markdown("""
<style>

/* Background */
.stApp {
background: linear-gradient(135deg, #667eea, #764ba2, #6dd5ed);
background-size: 400% 400%;
animation: gradientMove 10s ease infinite;
font-family: 'Segoe UI', sans-serif;
}

/* Gradient animation */
@keyframes gradientMove {
0% {background-position: 0% 50%;}
50% {background-position: 100% 50%;}
100% {background-position: 0% 50%;}
}

/* Title */
h1 {
color: white;
text-align: center;
font-weight: 700;
letter-spacing: 1px;
margin-bottom: 20px;
}

/* Glass container effect */
.main-container {
background: rgba(255, 255, 255, 0.15);
padding: 30px;
border-radius: 20px;
backdrop-filter: blur(10px);
box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

/* Inputs */
.stTextInput input, 
.stNumberInput input {
border-radius: 12px;
border: none;
padding: 10px;
background-color: rgba(255,255,255,0.9);
box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
}

/* Selectbox */
.stSelectbox div {
border-radius: 12px;
background-color: rgba(255,255,255,0.9);
}

/* Button */
div.stButton > button:first-child {
background: linear-gradient(135deg, #ff7eb3, #ff758c);
color: white;
border-radius: 14px;
height: 3em;
width: 100%;
font-size: 16px;
font-weight: 600;
border: none;
transition: all 0.3s ease;
}

/* Button hover animation */
div.stButton > button:hover {
transform: translateY(-2px) scale(1.02);
box-shadow: 0px 6px 18px rgba(0,0,0,0.3);
background: linear-gradient(135deg, #ff4e8c, #ff6a88);
}

/* Result Card */
.result-box {
background: rgba(255, 255, 255, 0.95);
padding: 25px;
border-radius: 18px;
box-shadow: 0px 6px 20px rgba(0,0,0,0.25);
margin-top: 20px;
}

/* Text inside result */
.result-box h3 {
color: #6a1b9a;
margin-bottom: 10px;
}

/* Scrollbar (optional but cool) */
::-webkit-scrollbar {
width: 8px;
}

::-webkit-scrollbar-thumb {
background: #888;
border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
background: #555;
}

</style>
""", unsafe_allow_html=True)

# Header
st.title("🌍 Tripy AI ")
st.write("Plan your perfect trip using AI")

st.divider()
col1, col2 = st.columns(2)

with col1:
    st.page_link("prompts.py", label="🏠 Trip Planner")

with col2:
    st.page_link("pages/prompts2.py", label="🗺 Routes")

# INPUT SECTION
col1, col2 = st.columns(2)

with col1:
    destination = st.text_input("📍 Destination")
    

with col2:
    days = st.number_input("📅 Days", min_value=1, max_value=15)

col3, col4 = st.columns(2)

with col3:
    budget = st.text_input("💰 Budget")

with col4:
    travel_type = st.selectbox(
        "👨‍👩‍👧 Travel Type",
        ["Solo", "Family", "Friends"]
    )

generate = st.button("🚀 Generate Trip Plan")

st.divider()

if destination:

    image_url = get_destination_image(destination)

    if image_url:
        st.image(
            image_url,
            caption=f"Explore beautiful places in {destination}",
            use_container_width=True
        )
    else:
        st.warning("Could not load destination image.")

# LLM
@st.cache_resource
def load_model():
    return OllamaLLM(
        model="llama3:latest",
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
""")

chain = prompt | llm

# RESULT SECTION
if generate:

    with st.spinner("Planning your trip... ✈️"):

        response = chain.invoke({
            "destination": destination,
            "days": days,
            "budget": budget,
            "travel_type": travel_type
        })

        st.divider()
        st.subheader("🗺 Your Travel Plan")

        st.markdown(
            f'<div class="result-box">{response}</div>',
            unsafe_allow_html=True
        )

# Footer
st.divider()
st.caption("✨ Plan smarter journeys with AI-powered travel planning")
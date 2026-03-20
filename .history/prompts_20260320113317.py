import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
import requests

# ------------------ IMAGE FUNCTION ------------------
def get_destination_image(destination):
    access_key = "kkxCdRbCgykRKN7986iOGH4TUo4kIfBgzq2I45QQrBc"
    url = f"https://api.unsplash.com/photos/random?query={destination}&client_id={access_key}"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data['urls']['regular']
    return None

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="AI Trip Planner",
    page_icon="🌍",
    layout="centered"
)

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>
.stApp {
background: linear-gradient(135deg, #667eea, #764ba2, #6dd5ed);
background-size: 400% 400%;
animation: gradientMove 10s ease infinite;
font-family: 'Segoe UI', sans-serif;
}
@keyframes gradientMove {
0% {background-position: 0% 50%;}
50% {background-position: 100% 50%;}
100% {background-position: 0% 50%;}
}
h1 {color: white; text-align: center;}
.main-container {
background: rgba(255, 255, 255, 0.15);
padding: 30px;
border-radius: 20px;
backdrop-filter: blur(10px);
box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}
.stTextInput input, .stNumberInput input {
border-radius: 12px;
background-color: rgba(255,255,255,0.9);
}
.stSelectbox div {
border-radius: 12px;
background-color: rgba(255,255,255,0.9);
}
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
div.stButton > button:hover {
transform: translateY(-2px) scale(1.02);
box-shadow: 0px 6px 18px rgba(0,0,0,0.3);
}
.result-box {
background: rgba(255, 255, 255, 0.95);
padding: 25px;
border-radius: 18px;
box-shadow: 0px 6px 20px rgba(0,0,0,0.25);
margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# ------------------ HEADER ------------------
st.title("🌍 Tripy AI")
st.write("Plan your perfect trip using AI")

# ------------------ NAVIGATION ------------------
if "page" not in st.session_state:
    st.session_state.page = "trip"

colA, colB = st.columns(2)

with colA:
    if st.button("🏠 Trip Planner"):
        st.session_state.page = "trip"

with colB:
    if st.button("🗺 Routes"):
        st.session_state.page = "routes"

st.divider()

# ------------------ LLM ------------------
@st.cache_resource
def load_model():
    return OllamaLLM(model="llama3:latest", temperature=0.3)

llm = load_model()

# ================== TRIP PLANNER PAGE ==================
if st.session_state.page == "trip":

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

    if destination:
        image_url = get_destination_image(destination)
        if image_url:
            st.image(image_url, caption=f"Explore {destination}", use_container_width=True)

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

    if generate:
        with st.spinner("Planning your trip... ✈️"):
            response = chain.invoke({
                "destination": destination,
                "days": days,
                "budget": budget,
                "travel_type": travel_type
            })

            st.subheader("🗺 Your Travel Plan")
            st.markdown(f'<div class="result-box">{response}</div>', unsafe_allow_html=True)

# ================== ROUTES PAGE ==================
if st.session_state.page == "routes":

    st.subheader("🗺 Route Finder")

    source = st.text_input("📍 From")
    destination_route = st.text_input("🎯 To")

    mode = st.selectbox(
        "🚗 Mode of Transport",
        ["Road", "Train", "Flight"]
    )

    if st.button("Show Route"):
        if source and destination_route:

            route_prompt = f"""
Provide the {mode} route from {source} to {destination_route}.
Return ONLY like:
Place1 -> Place2 -> Place3
"""

            route = llm.invoke(route_prompt)

            steps = [s.strip() for s in route.split("->") if s.strip()]

            flow = "flowchart LR\nlinkStyle default curve:basis;\n"

            for i, step in enumerate(steps):
                flow += f'{i}(( {step} )):::level\n'

            for i in range(len(steps)-1):
                flow += f'{i} ==> {i+1}\n'

            flow += """
classDef level fill:#a855f7,color:white,stroke:#6b21a8,stroke-width:3px;
linkStyle default stroke:#facc15,stroke-width:3px;
"""

            st.markdown("### 🎮 Route Flow")
            st.markdown(f"```mermaid\n{flow}\n```")

        else:
            st.warning("Enter source and destination")

# ------------------ FOOTER ------------------
st.divider()
st.caption("✨ Plan smarter journeys with AI-powered travel planning")
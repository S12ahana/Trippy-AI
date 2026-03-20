import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
import requests


# -----------------------------
# FUNCTION TO GET DESTINATION IMAGE
# -----------------------------
def get_destination_image(destination):

    access_key = "kkxCdRbCgykRKN7986iOGH4TUo4kIfBgzq2I45QQrBc"

    url = f"https://api.unsplash.com/photos/random?query={destination}&client_id={access_key}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data['urls']['regular']
    else:
        return None


# -----------------------------
# PAGE SETTINGS
# -----------------------------
st.set_page_config(
    page_title="AI Trip Planner",
    page_icon="🌍",
    layout="centered"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

.stApp {
background: linear-gradient(135deg,#e0f7fa,#e1bee7);
}

h1 {
color: #4a148c;
text-align: center;
}

.stTextInput input {
border-radius: 10px;
border: 1px solid #9c27b0;
}

.stNumberInput input {
border-radius: 10px;
border: 1px solid #9c27b0;
}

.stSelectbox div {
border-radius: 10px;
}

div.stButton > button:first-child {
background-color: #7b1fa2;
color: white;
border-radius: 12px;
height: 3em;
width: 100%;
font-size:16px;
}

div.stButton > button:hover {
background-color: #4a148c;
color:white;
}

.result-box {
background-color:white;
padding:20px;
border-radius:15px;
box-shadow:0px 4px 12px rgba(0,0,0,0.2);
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# HEADER
# -----------------------------
st.title("🌍 Tripy AI")
st.write("Plan your perfect trip using AI")

st.divider()


# -----------------------------
# INPUT SECTION
# -----------------------------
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


# -----------------------------
# SHOW DESTINATION IMAGE
# -----------------------------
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


# -----------------------------
# LOAD LLM (CACHED)
# -----------------------------
@st.cache_resource
def load_model():
    return OllamaLLM(
        model="llama3:latest",
        temperature=0.3
    )


llm = load_model()


# -----------------------------
# PROMPT
# -----------------------------
prompt = PromptTemplate.from_template("""
You are an expert travel planner.

Create a {days}-day travel plan for {destination}.

Budget: {budget}
Travel type: {travel_type}

Provide:
1. Day-wise itinerary
2. Budget breakdown
3. Recommended foods
4. Must visit attractions
""")


chain = prompt | llm


# -----------------------------
# RESULT SECTION
# -----------------------------
if generate:

    if destination == "" or budget == "":
        st.warning("Please fill all fields.")
    else:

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


# -----------------------------
# FOOTER
# -----------------------------
st.divider()
st.caption("✨ Plan smarter journeys with AI-powered travel planning")
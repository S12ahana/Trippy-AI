import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

# ------------------ LLM SETUP ------------------
llm = ChatOllama(model="llama3")

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Route Planner", layout="centered")

# ------------------ CUSTOM CSS (SINGLE COLOR THEME) ------------------
st.markdown("""
<style>

/* Background - Single Color */
.stApp {
background-color: #1e293b;
font-family: 'Segoe UI', sans-serif;
}

/* Title */
h1 {
color: #f8fafc;
text-align: center;
}

/* Glass container */
.main-container {
background: rgba(255, 255, 255, 0.08);
padding: 30px;
border-radius: 20px;
backdrop-filter: blur(8px);
box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

/* Inputs */
.stTextInput input {
border-radius: 12px;
background-color: #f1f5f9;
border: none;
}

/* Radio */
.stRadio > div {
color: white;
}

/* Button */
div.stButton > button:first-child {
background-color: #38bdf8;
color: black;
border-radius: 14px;
height: 3em;
width: 100%;
font-size: 16px;
font-weight: 600;
border: none;
transition: all 0.3s ease;
}

div.stButton > button:hover {
background-color: #0ea5e9;
transform: scale(1.03);
}

/* Subheading */
h3 {
color: #e2e8f0;
}

</style>
""", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.markdown("<h1>🗺️ AI Route Flow Planner</h1>", unsafe_allow_html=True)

# ------------------ MAIN CONTAINER ------------------
st.markdown('<div class="main-container">', unsafe_allow_html=True)

# ------------------ INPUTS ------------------
source = st.text_input("📍 From")
destination = st.text_input("🎯 To")

mode = st.radio(
    "🚗 Select Mode of Transport",
    ["🚗 Road", "🚆 Train", "✈️ Flight"]
)

mode = mode.split(" ")[1]

# ------------------ PROMPT ------------------
prompt = PromptTemplate(
    input_variables=["source", "destination", "mode"],
    template="""
Provide the {mode} route from {source} to {destination}.

Return ONLY in this format:
Step1 -> Step2 -> Step3 -> Step4

Example:
Chennai -> Vellore -> Krishnagiri -> Bangalore

No explanation.
"""
)

# ------------------ FLOWCHART FUNCTION ------------------
def create_flowchart(route_text, mode):
    steps = [s.strip() for s in route_text.split("->") if s.strip()]

    icon = {
        "Road": "🚗",
        "Train": "🚆",
        "Flight": "✈️"
    }.get(mode, "📍")

    flow = "flowchart TD\n"

    # Nodes
    for i, step in enumerate(steps):
        if i == 0:
            flow += f'A["🏁 {step}"]:::start\n'
        elif i == len(steps) - 1:
            flow += f'{i}["🎯 {step}"]:::end\n'
        else:
            flow += f'{i}["{icon} {step}"]:::middle\n'

    # Connections
    for i in range(len(steps) - 1):
        if i == 0:
            flow += f'A --> {i+1}\n'
        else:
            flow += f'{i} --> {i+1}\n'

    # Styles
    flow += """
classDef start fill:#22c55e,color:white,stroke:none;
classDef end fill:#ef4444,color:white,stroke:none;
classDef middle fill:#ffffff,color:#1e293b,stroke:#38bdf8,stroke-width:2px;
linkStyle default stroke:#38bdf8,stroke-width:2px;
"""

    return flow

# ------------------ BUTTON ------------------
if st.button("Show Route Flow"):
    if source and destination:
        with st.spinner("Generating route..."):
            response = llm.invoke(
                prompt.format(
                    source=source,
                    destination=destination,
                    mode=mode
                )
            ).content

            flowchart = create_flowchart(response, mode)

        st.markdown("### 🗺️ Route Flowchart")
        st.markdown(f"```mermaid\n{flowchart}\n```")

    else:
        st.warning("Please enter source and destination!")

# ------------------ END CONTAINER ------------------
st.markdown('</div>', unsafe_allow_html=True)
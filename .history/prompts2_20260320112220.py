import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

# ------------------ LLM SETUP ------------------
llm = ChatOllama(model="llama3")

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Route Planner", layout="centered")

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>

/* Background */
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

/* Title */
h1 {
color: white;
text-align: center;
}

/* Glass container */
.main-container {
background: rgba(255, 255, 255, 0.15);
padding: 30px;
border-radius: 20px;
backdrop-filter: blur(10px);
box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

/* Inputs */
.stTextInput input {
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

div.stButton > button:hover {
transform: translateY(-2px);
box-shadow: 0px 6px 18px rgba(0,0,0,0.3);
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

# ------------------ ADVANCED FLOWCHART FUNCTION ------------------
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
classDef start fill:#00c853,color:white,stroke:none;
classDef end fill:#d50000,color:white,stroke:none;
classDef middle fill:#ffffff,color:#333,stroke:#6a1b9a,stroke-width:2px;
linkStyle default stroke:#ff758c,stroke-width:2px;
"""

    return flow

# ------------------ BUTTON ACTION ------------------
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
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

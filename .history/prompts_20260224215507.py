from langchain.prompts import PromptTemplate

trip_prompt = PromptTemplate(
    input_variables=["destination", "days", "budget", "travel_type"],
    template="""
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
"""
)
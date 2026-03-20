from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

def main():
    # Load Ollama model
    llm = Ollama(model="llama3:latest")

    # Create prompt
    prompt = PromptTemplate.from_template("""
You are an expert travel planner.

Create a {days}-day travel plan for {destination}.

Budget: {budget}
Travel type: {travel_type}

Provide:
1. Day-wise itinerary
2. Budget breakdown
2. Food recommendations
4. Travel tips
5. Packing suggestions

Make it detailed and practical.
""")

    # LCEL chain (modern way)
    chain = prompt | llm

    print("🌍 Welcome to AI Trip Planner")
    print("Type 'exit' anytime to quit\n")

    while True:
        destination = input("Enter destination: ")
        if destination.lower() == "exit":
            break

        days = input("Number of days: ")
        budget = input("Budget: ")
        travel_type = input("Travel type (solo/family/friends): ")

        response = chain.invoke({
            "destination": destination,
            "days": days,
            "budget": budget,
            "travel_type": travel_type
        })

        print("\n✈️ Your Trip Plan:\n")
        print(response)
        print("\n" + "-"*50 + "\n")

if __name__ == "__main__":
    main()
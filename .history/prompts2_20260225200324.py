from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate


def main():
    llm = OllamaLLM(model="llama3")

    prompt = PromptTemplate.from_template("""
You are an expert travel planner.

Create a detailed {days}-day trip plan for {destination}
for {members} people.

Travel Type:
1 = Budget
2 = Standard
3 = Luxury

Selected Travel Type: {travel_type}

Based on the itinerary, provide:

1. Day-wise itinerary
2. Detailed budget breakdown (Accommodation, Food, Transport, Activities, Miscellaneous)
3. Food recommendations
4. Travel tips
5. Packing suggestions

IMPORTANT BUDGET INSTRUCTIONS:

- First calculate COST PER PERSON in INR.
- Then calculate TOTAL COST for all {members} members combined.
- Show a proper cost breakdown table.
- Clearly separate per-person cost and total group cost.

Finally display clearly:

COST PER PERSON: ₹XXXX  
TOTAL COST FOR {members} MEMBERS: ₹XXXX
""")

    chain = prompt | llm

    print("🌍 Welcome to AI Trip Planner\n")

    destination = input("Destination: ")
    days = input("Number of days: ")
    members = input("Number of members: ")

    print("\nTravel Type:")
    print("1 - Budget")
    print("2 - Standard")
    print("3 - Luxury")

    travel_type = input("Choose travel type (1/2/3): ")

    # Convert travel type number to readable text
    travel_type_map = {
        "1": "Budget",
        "2": "Standard",
        "3": "Luxury"
    }

    selected_type = travel_type_map.get(travel_type, "Budget")

    response = chain.invoke({
        "destination": destination,
        "days": days,
        "members": members,
        "travel_type": selected_type
    })

    print("\n✈️ Trip Plan & Budget Estimate:\n")
    print(response)


if __name__ == "__main__":
    main()
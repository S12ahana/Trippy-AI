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

Based on the itinerary, estimate:

1. Day-wise itinerary
2. Budget breakdown
2. Food recommendations
4. Travel tips
5. Packing suggestions

Then calculate and show the final Estimated Total Budget in INR.

Important:
Show a proper cost breakdown table.
Finally display:

ESTIMATED TOTAL BUDGET: ₹XXXX
""")

    chain = prompt | llm

    print("🌍 Welcome to AI Trip Planner\n")

    destination = input("Destination: ")
    if destination.lower() == "exit":
            break
    days = input("Number of days: ")
    members = input("Number of members: ")

    print("\nTravel Type:")
    print("1 - Budget")
    print("2 - Standard")
    print("3 - Luxury")

    travel_type = input("Choose travel type (1/2/3): ")

    response = chain.invoke({
        "destination": destination,
        "days": days,
        "members": members,
        "travel_type": travel_type
    })

    print("\n✈️ Trip Plan & Budget Estimate:\n")
    print(response)


if __name__ == "__main__":
    main()
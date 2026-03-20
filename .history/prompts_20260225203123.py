from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate


# -----------------------------
# Budget Calculation Engine
# -----------------------------
def calculate_budget(days, members, travel_category):
    days = int(days)
    members = int(members)

    if travel_category == "Budget":
        per_day_cost = 3000
        flight_cost = 15000
    elif travel_category == "Standard":
        per_day_cost = 6000
        flight_cost = 25000
    else:  # Luxury
        per_day_cost = 12000
        flight_cost = 40000

    per_person_total = (per_day_cost * days) + flight_cost
    total_group_cost = per_person_total * members

    return per_person_total, total_group_cost


def main():
    llm = Ollama(model="llama3:latest")

    # -----------------------------
    # Chain 1: Itinerary Generator
    # -----------------------------
    itinerary_prompt = PromptTemplate.from_template("""
You are an expert travel planner.

Create a detailed {days}-day itinerary for {destination}
for a {travel_style} trip.

Travel category: {travel_category}

Provide:
1. Day-wise itinerary
2. Major cities covered
3. Key attractions

Do NOT include hotel suggestions.
""")

    itinerary_chain = itinerary_prompt | llm

    # -----------------------------
    # Chain 2: Hotel Suggestion
    # -----------------------------
    hotel_prompt = PromptTemplate.from_template("""
You are a hotel recommendation expert.

Based on the following itinerary:

{itinerary_output}

Suggest suitable hotels in each city
according to travel category: {travel_category}.

Provide:
- 2–3 hotel type suggestions per city
- Area recommendations
- Why they are suitable
""")

    hotel_chain = hotel_prompt | llm

    print("🌍 Welcome to AI Trip Planner (Sequential Version)\n")

    destination = input("Enter destination: ")
    days = input("Number of days: ")
    members = input("Number of members: ")

    print("\nTravel Category:")
    print("1 - Budget")
    print("2 - Standard")
    print("3 - Luxury")

    category_input = input("Choose category (1/2/3): ")

    category_map = {
        "1": "Budget",
        "2": "Standard",
        "3": "Luxury"
    }

    travel_category = category_map.get(category_input, "Standard")

    travel_style = input("Travel type (solo/family/friends): ")

    # -----------------------------
    # Step 1: Generate Itinerary
    # -----------------------------
    itinerary_output = itinerary_chain.invoke({
        "destination": destination,
        "days": days,
        "travel_style": travel_style,
        "travel_category": travel_category
    })

    # -----------------------------
    # Step 2: Generate Hotels (Sequential)
    # -----------------------------
    hotel_output = hotel_chain.invoke({
        "itinerary_output": itinerary_output,
        "travel_category": travel_category
    })

    # -----------------------------
    # Step 3: Budget Calculation
    # -----------------------------
    per_person, total_cost = calculate_budget(days, members, travel_category)

    # -----------------------------
    # Final Output
    # -----------------------------
    print("\n✈️ ITINERARY PLAN:\n")
    print(itinerary_output)

    print("\n🏨 HOTEL SUGGESTIONS:\n")
    print(hotel_output)

    print("\n💰 ESTIMATED BUDGET SUMMARY (INR)")
    print("-" * 40)
    print(f"Cost per person: ₹{per_person}")
    print(f"Total cost for {members} members: ₹{total_cost}")
    print("\nNote: Budget is estimated based on travel category.\n")


if __name__ == "__main__":
    main()
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

def calculate_total_budget(budget_per_person, members):
    """
    Calculates total trip budget.
    """
    if budget_per_person < 0 or members < 0:
        raise ValueError("Budget and members must be positive numbers.")
    
    return budget_per_person * members


def main():
    llm = OllamaLLM(model="llama3")

    prompt = PromptTemplate.from_template("""
You are an expert travel planner.

Create a {days}-day travel plan for {destination}.

Total Budget: ₹{total_budget}
Travel type: Family
Number of members: {members}

Provide:
1. Day-wise itinerary
2. Budget breakdown
3. Food suggestions
4. Travel tips

Make it detailed and practical.
""")

    chain = prompt | llm

    print("🌍 Welcome to AI Family Trip Planner\n")

    destination = input("Destination: ")
    days = input("Number of days: ")

    budget_per_person = int(input("Budget per person: ₹"))
    members = int(input("Number of family members: "))

    # ✅ Using function here
    total_budget = calculate_total_budget(budget_per_person, members)

    print(f"\n💰 Total Trip Budget: ₹{total_budget}\n")

    response = chain.invoke({
        "destination": destination,
        "days": days,
        "total_budget": total_budget,
        "members": members
    })

    print("\n✈️ Trip Plan:\n")
    print(response)


if __name__ == "__main__":
    main()
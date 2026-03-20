from langchain_community.llms import Ollama
from langchain.chains import LLMChain
from prompts import trip_prompt

def main():
    # Load Ollama model
    llm = Ollama(model="llama3")

    # Create chain
    chain = LLMChain(llm=llm, prompt=trip_prompt)

    print("🌍 Welcome to AI Trip Planner")
    print("Type 'exit' anytime to quit\n")

    while True:
        destination = input("Enter destination: ")
        if destination.lower() == "exit":
            break

        days = input("Number of days: ")
        budget = input("Budget: ")
        travel_type = input("Travel type (solo/family/friends): ")

        response = chain.run(
            destination=destination,
            days=days,
            budget=budget,
            travel_type=travel_type,
        )

        print("\n✈️ Your Trip Plan:\n")
        print(response)
        print("\n" + "-"*50 + "\n")

if __name__ == "__main__":
    main()
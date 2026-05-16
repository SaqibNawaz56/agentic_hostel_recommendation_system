from agents.search_agent import search_agent
from agents.analysis_agent import analysis_agent
from agents.recommendation_agent import recommendation_agent

budget = int(input("Enter budget: "))
location = input("Enter preferred location: ")

# Agent 1
rooms = search_agent(budget, location)

# Agent 2
analyzed = analysis_agent(rooms, budget, location)

# Agent 3
recommendations = recommendation_agent(analyzed)

if not recommendations:
    print(f"\nNo rooms found under PKR {budget:,} for {location}.")
    raise SystemExit

print("\nTop Recommendations:\n")

for room in recommendations:
    print(f"{room['title']} - PKR {room['price']:,} - Score: {room['total_score']}")

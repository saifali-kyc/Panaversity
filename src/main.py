from crewai import Crew, Process
from agents import TravelAgents
from tasks import TravelTasks
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

class TripCrew:
    def __init__(self, origin, cities, budget, interests, travel_dates, 
                 num_persons=1, travel_mode="By Air", num_nights=3, status_callback=None):
        self.origin = origin
        self.cities = cities
        self.budget = budget
        self.interests = interests
        self.travel_dates = travel_dates
        self.num_persons = num_persons
        self.travel_mode = travel_mode
        self.num_nights = num_nights
        self.status_callback = status_callback

    def run(self):
        # Instantiate Agents
        agents = TravelAgents()
        research_agent = agents.destination_research_agent()
        budget_agent = agents.budget_analysis_agent()
        itinerary_agent = agents.itinerary_agent()
        booking_agent = agents.booking_agent()

        # Instantiate Tasks
        tasks = TravelTasks()
        
        # Helper to wrap callback safely
        def make_callback(message):
            if self.status_callback:
                return lambda output: self.status_callback(message)
            return None

        research_task = tasks.destination_research_task(
            research_agent, self.origin, self.cities, self.interests, self.budget, self.travel_dates,
            self.num_persons, self.travel_mode, self.num_nights
        )
        research_task.callback = make_callback("✅ Destination Research Completed")

        budget_task = tasks.budget_analysis_task(
            budget_agent, self.origin, self.cities, self.interests, self.budget, self.travel_dates,
            self.num_persons, self.travel_mode, self.num_nights
        )
        budget_task.callback = make_callback("✅ Budget Analysis Completed")

        itinerary_task = tasks.itinerary_task(
            itinerary_agent, self.origin, self.cities, self.interests, self.budget, self.travel_dates,
            self.num_persons, self.travel_mode, self.num_nights
        )
        itinerary_task.callback = make_callback("✅ Itinerary Planning Completed")

        booking_task = tasks.booking_task(
            booking_agent, self.origin, self.cities, self.interests, self.budget, self.travel_dates,
            self.num_persons, self.travel_mode, self.num_nights
        )
        booking_task.callback = make_callback("✅ Booking Options Found")

        # Create Crew
        crew = Crew(
            agents=[research_agent, budget_agent, itinerary_agent, booking_agent],
            tasks=[research_task, budget_task, itinerary_task, booking_task],
            process=Process.sequential,
            memory=False,
            cache=True,
            verbose=True
        )

        result = crew.kickoff()
        return result

if __name__ == "__main__":
    print("## Welcome to the AI Travel Planner Crew ##")
    print("---------------------------------------------")
    origin = input("From where will you be traveling? ")
    cities = input("What are the cities you are interested in visiting? ")
    budget = input("What is your budget range? ")
    travel_dates = input("When do you plan to travel? ")
    interests = input("What are some of your high level interests and hobbies? ")
    
    trip_crew = TripCrew(origin, cities, budget, interests, travel_dates)
    result = trip_crew.run()
    
    print("\n\n########################")
    print("## Here is your Trip Plan ##")
    print("########################\n")
    print(result)

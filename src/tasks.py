from crewai import Task
from textwrap import dedent

class TravelTasks:
    def destination_research_task(self, agent, origin, cities, interests, budget, travel_dates, 
                                  num_persons, travel_mode, num_nights):
        return Task(
            description=dedent(f"""
                Analyze and select the best city for the trip based on specific 
                criteria such as weather patterns, seasonal events, and travel costs. 
                
                **ROAD TRIP LOGIC**: If Mode of Travel is "By Road", you MUST also identify 
                at least two major cities or interesting stops along the route from 
                {origin} to {cities}. Research their highlights.
                
                Your final answer must be a detailed report on the chosen destination city, 
                including travel costs, weather forecast, and top attractions.
                If traveling by road, include a brief "Route Highlights" section.
                **CRITICAL**: Include a dedicated "Interests Deep Dive" section that explores 
                hidden gems and specific activities related to the user's interests: {interests}.
                
                Parameters:
                Origin: {origin}
                Cities: {cities}
                Interests: {interests}
                Budget: {budget}
                Travel Dates: {travel_dates}
                Number of Persons: {num_persons}
                Mode of Travel: {travel_mode}
                Number of Nights Stay: {num_nights}

                Note: All costs must be calculated and displayed in Pakistani Rupee (PKR).
            """),
            agent=agent,
            expected_output="A detailed report on the best city to visit, including travel costs, weather, and top attractions (and route highlights if by road)."
        )

    def budget_analysis_task(self, agent, origin, cities, interests, budget, travel_dates, 
                             num_persons, travel_mode, num_nights):
        return Task(
            description=dedent(f"""
                Create a comprehensive budget for the trip. 
                Estimate costs for travel (based on mode), accommodation (for {num_nights} nights), food, and daily activities for {num_persons} persons.
                
                **ROAD TRIP BUDGET**: If Mode of Travel is "By Road", include estimates for 
                fuel, tolls, and any overnight stays in route cities (minimum 1 night if the journey is long).
                
                Provide tips on how to save money without compromising the experience.
                
                Parameters:
                Origin: {origin}
                Cities: {cities}
                Interests: {interests}
                Budget: {budget}
                Travel Dates: {travel_dates}
                Number of Persons: {num_persons}
                Mode of Travel: {travel_mode}
                Number of Nights Stay: {num_nights}

                Note: All costs must be calculated and displayed in Pakistani Rupee (PKR).
            """),
            agent=agent,
            expected_output=f"A detailed budget breakdown for {num_persons} persons with cost estimates for key categories and money-saving tips."
        )

    def itinerary_task(self, agent, origin, cities, interests, budget, travel_dates, 
                       num_persons, travel_mode, num_nights):
        return Task(
            description=dedent(f"""
                Develop a detailed day-by-day itinerary for the trip. 
                The itinerary should cover {num_nights} nights and {num_nights + 1} days.
                
                **ROAD TRIP ITINERARY**: If Mode of Travel is "By Road", the itinerary MUST 
                include at least one intermediate stop in a city along the route for a 
                minimum of 1 night stay. Include interest-based activities ({interests}) 
                available in these route cities.
                
                Include recommended activities, dining options, and logistics.
                Ensure the itinerary is well-paced and covers the user's interests.
                **EXTRA FOCUS**: For each day, provide at least one highly detailed activity 
                specifically matching the user's interests: {interests}. Explain why it matches.
                
                Parameters:
                Origin: {origin}
                Cities: {cities}
                Interests: {interests}
                Budget: {budget}
                Travel Dates: {travel_dates}
                Number of Persons: {num_persons}
                Mode of Travel: {travel_mode}
                Number of Nights Stay: {num_nights}
                
                Note: All costs must be calculated and displayed in Pakistani Rupee (PKR).
            """),
            agent=agent,
            expected_output=f"A detailed {num_nights + 1}-day travel itinerary with timed activities and dining recommendations."
        )

    def booking_task(self, agent, origin, cities, interests, budget, travel_dates, 
                     num_persons, travel_mode, num_nights):
        return Task(
            description=dedent(f"""
                Find and recommend the best travel and hotel options.
                Provide specific booking links or details for the selected options.
                Compare prices and choose the best value for money for {num_persons} persons and {num_nights} nights.
                
                **ROAD TRIP BOOKINGS**: If Mode of Travel is "By Road", provide travel 
                logistics (car rental or fuel/route guidance) and suggest hotels for 
                intermediate stops in route cities (min 1 night stay).
                
                **FINAL INSTRUCTION (MANDATORY)**: Your final answer MUST be a complete, 
                comprehensive travel guide. You MUST include these exact sections in this specific order:
                1. **Destination Research**: Summary of why this city was chosen and its highlights.
                2. **Travel Information**: Specific travel options (via {travel_mode}) with details and costs in PKR for {num_persons} persons. If by road, include route stops and distance.
                3. **Booking Links & Final Selection**: Selected travel and hotel selection links with a summary of why they were chosen.
                4. **Hotel Recommendations**: Provide at least 3 suitable hotel options. For each, include the hotel name, a brief description of why it fits the budget and interests, specific pricing in PKR per night, and any relevant amenities. Include hotels for route stops if by road.
                5. **Budget Analysis**: Detailed breakdown in PKR for {num_persons} persons and {num_nights} nights.
                6. **Interests Deep Dive**: Detailed exploration of hidden gems matching: {interests}. For road trips, include gems found in route cities.
                7. **Day-by-Day Itinerary**: Personalized {num_nights + 1}-day schedule with interest-based details.
                8. **Additional Recommendations**: Any other relevant tips, cultural etiquette, or safety advice.

                **FORMATTING RULES**:
                - Use standard Markdown (headings, bullet points, bold text).
                - **DO NOT** use code blocks (```) for the itinerary or any other section.
                - Ensure the "Day-by-Day Itinerary" is formatted as a clean list of events, not a mono-spaced code block.
                
                Parameters:
                Origin: {origin}
                Cities: {cities}
                Interests: {interests}
                Budget: {budget}
                Travel Dates: {travel_dates}
                Number of Persons: {num_persons}
                Mode of Travel: {travel_mode}
                Number of Nights Stay: {num_nights}
                
                Note: All costs must be calculated and displayed in Pakistani Rupee (PKR).
            """),
            agent=agent,
            expected_output=f"A clean, professionally formatted Markdown Travel Guide (NO code blocks) for {num_persons} persons, {num_nights} nights stay, traveling {travel_mode}."
        )

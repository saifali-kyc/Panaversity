import streamlit as st
from main import TripCrew
from datetime import datetime
import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

# Add src directory to path so imports work
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

st.set_page_config(page_title="AI Travel Planner", layout="wide")

st.title("✈️ AI Travel Planning Agent System")
st.markdown("---")

with st.sidebar:
    st.header("Trip Details")
    origin = st.text_input("Origin (Where are you starting?)", "Karachi")
    cities = st.text_input("Destination (Where do you want to go?)", "Islamabad")
    budget_input = st.text_input("Budget Range (PKR)", "100,000 - 200,000")
    
    # Helper to clean and format budget
    def format_budget(b_str):
        # Remove "PKR" or "Rs" case-insensitively
        clean = b_str.upper().replace("PKR", "").replace("RS", "").strip()
        # Ensure numbers have commas (if it's a simple range or number)
        # Note: This is a basic formatter for the string passed to agents
        return clean

    budget = format_budget(budget_input)
    travel_dates = st.text_input("Travel Dates", "January 2026")
    num_persons = st.sidebar.number_input("Number of Persons", min_value=1, value=1)
    travel_mode = st.sidebar.selectbox("Mode of Travel", ["By Air", "By Road", "By Train"])
    num_nights = st.sidebar.number_input("Number of Nights Stay", min_value=1, value=3)
    interests = st.text_area("Interests & Hobbies", "Food, History, Technology")
    
    plan_button = st.button("Plan My Trip")
    
    st.markdown("---")
    if st.button("🛑 Quit Application"):
        st.warning("Shutting down the server and terminating the batch job... You can now close this browser tab.")
        import os
        import signal
        # Kill the current process (Streamlit server) which will end the batch file execution
        os._exit(0)

    st.markdown("---")
    st.subheader("🛠️ Technology Stack")
    model_name = os.getenv("MODEL_NAME", "openrouter/auto")
    model_display = model_name.replace(":", " (") + ")" if ":" in model_name else model_name
    if "openrouter" not in model_display.lower():
        model_display = f"{model_display} (OpenRouter)"

    st.info(f"""
    - **Framework**: CrewAI
    - **LLM**: {model_display}
    - **Search**: Serper Dev
    - **Frontend**: Streamlit
    - **Currency**: PKR (Localized)
    """)

if plan_button:
    if not os.getenv("OPENROUTER_API_KEY"):
        st.error("Please set the OPENROUTER_API_KEY in the .env file.")
    else:
        start_now = datetime.now()
        start_time = start_now.strftime("%H:%M:%S")
        # Create a Status Container to animate progress
        with st.status("🤖 **AI Agents are planning your trip...**", expanded=True) as status:
            st.write(f"🕒 **Start Time:** {start_time}")
            st.write("🚀 Starting the Crew...")
            
            # Define the callback function that will run on task completion
            def update_status(message):
                st.write(message)
            
            try:
                # Initialize Crew with the callback
                trip_crew = TripCrew(
                    origin, cities, budget, interests, travel_dates,
                    num_persons=num_persons, travel_mode=travel_mode, num_nights=num_nights,
                    status_callback=update_status
                )
                
                # Run the Crew
                result = trip_crew.run()
                
                end_now = datetime.now()
                end_time = end_now.strftime("%H:%M:%S")
                
                # Calculate total time
                duration = end_now - start_now
                total_seconds = int(duration.total_seconds())
                mins, secs = divmod(total_seconds, 60)
                hours, mins = divmod(mins, 60)
                time_str = f"{hours}h {mins}m {secs}s" if hours > 0 else f"{mins}m {secs}s"

                # Update status to complete
                status.update(label="✅ Trip Planning Complete!", state="complete", expanded=False)
                
                st.success(f"Trip successfully planned! (Start: {start_time} | End: {end_time} | Total Time: {time_str})")
                st.markdown("## 🗺️ Your Trip Plan")
                st.markdown(result)
            except Exception as e:
                st.error(f"An error occurred: {e}")
                status.update(label="❌ Planning Failed", state="error")

st.markdown("---")
model_display = os.getenv("MODEL_NAME", "Gemini")
st.markdown(f"Powered by CrewAI & {model_display}")

# ✈️ AI Travel Planning Agent System

## Overview
The **AI Travel Planning Agent System** is a high-performance, multi-agent application designed to automate complex travel planning. Powered by **CrewAI** and **OpenRouter**, it coordinates a team of specialized AI agents to provide personalized travel guides.

## 🚀 Key Features
*   **Multi-Agent Architecture**: Four specialized agents work in a stateful sequence.
*   **OpenRouter Integration**: Supports flexible LLM switching (currently using **OpenRouter Auto**).
*   **Localized Currency**: All costs are calculated and displayed in **Pakistani Rupees (PKR)** with automatic input cleaning.
*   **Performance Optimized**: 
    *   **Persistent Caching**: Speeds up repeat queries.
    *   **Iteration Limits**: Prevents agents from getting stuck in long loops.
*   **Interactive UI**: Streamlit dashboard with **real-time progress tracking**, **execution timestamps**, and a dedicated **Technology Stack** overview in the sidebar.
*   **Stability**: Telemetry and memory conflicts resolved for multi-threaded Windows environments.

## 🛠️ Installation

1.  **Clone the repository**.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Environment Setup**:
    Create a `.env` file in the root directory:
    ```env
    OPENROUTER_API_KEY=your_key
    SERPER_API_KEY=your_key
    MODEL_NAME=openrouter/auto
    OPENAI_API_KEY=NA
    OTEL_SDK_DISABLED=true
    CREWAI_TELEMETRY_DISABLED=true
    ```

## 🖥️ Usage

### One-Click Launch (Recommended)
Double-click the **`run_app.bat`** file in the project directory.

### Manual Launch
```bash
.\trip_adv\Scripts\python.exe -m streamlit run src/app.py
```

## 🏗️ Architecture
*   **`src/agents.py`**: Defines agents with optimized tool sets and caching.
*   **`src/tasks.py`**: Contains strict task templates with localized PKR and formatting constraints.
*   **`src/main.py`**: The orchestration logic.
*   **`src/app.py`**: Streamlit frontend with timing and status callbacks.

## 🤖 Agents
1.  **Senior Travel Researcher**: Performs deep-dive research into destinations and interests.
2.  **Travel Budget Specialist**: Provides accurate financial breakdowns in PKR.
3.  **Master Travel Planner**: Crafts the personalized day-by-day itinerary.
4.*   **Logistics Manager**: Finalizes flight and hotel options and compiles the final 7-section report (Research, Flights, Interests, Budget, Itinerary, Hotels, and Links).

# Project Report: AI Travel Planning Agent System

## 1. Introduction
This project automates travel planning using a multi-agent AI "Crew". By delegating research, finance, planning, and logistics to specialized agents, we achieve high-quality, personalized results that are localized for the Pakistani market.

## 2. Updated Architecture
### 2.1 Core Frameworks
*   **CrewAI**: Orchestrates sequential agent tasks with context preservation.
*   **OpenRouter**: Provides access to a wide range of LLMs through a single API with automatic model selection.
*   **Streamlit**: Powers the user interface.

### 2.2 Agent Workflow
1.  **Researcher**: Uncovers hidden gems based on user interests.
2.  **Budget Specialist**: Calculates flight/hotel/food estimates in **PKR**.
3.  **Planner**: Crafts a detailed markdown itinerary.
4.  **Logistics Manager**: Finds actual flight/hotel options matching the schedule, providing at least 3 detailed hotel recommendations with pricing in PKR.
3.  **Output**: A comprehensive 7-section travel guide displayed to the user.

## 3. Key Challenges & Solutions
### 3.1 Model Migration
*   **Issue**: Initial dependency on the `google-generativeai` SDK was region-locked or version-stale.
*   **Solution**: Migrated to **OpenRouter** via `crewai.LLM`. This improved reliability and allowed us to leverage **OpenRouter's automatic model selection** for optimal performance and intelligent reasoning.

### 3.2 Stability in Multi-threaded UI
*   **Issue**: CrewAI's default telemetry and memory attempted to use signal handlers and OpenAI embeddings, which conflicted with Streamlit on Windows.
*   **Solution**: Suppressed OTEL/Telemetry in `.env` and disabled `memory=True` to resolve the `SIGTERM` and `AuthenticationError: NA` crashes.

### 3.3 Performance Tuning
*   **Caching**: Implemented agent-level caching to skip redundant tool usage.
*   **Iteration Limits**: Set `max_iter` constraints to ensure agents deliver results within a predictable timeframe.

## 4. UI Enhancements
*   **Progress Tracking**: Real-time status updates via `st.status`.
*   **Execution Timer**: Capture and display Start, End, and Total activity duration to the user.
*   **Input Validation**: Automated cleaning of budget fields (strips "PKR", "Rs" automatically).
*   **Output Formatting**: Strictly enforced standard Markdown for itineraries (removed mono-spaced code blocks) for a premium, readable user experience.

## 5. Conclusion
The system is now a state-of-the-art, localized travel assistant. It demonstrates a robust solution to the "unpredictable LLM" problem by using strict task constraints, caching, and a highly stable multi-agent orchestration.

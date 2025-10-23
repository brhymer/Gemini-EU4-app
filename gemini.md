# EU4 Idea Group Randomizer Project Context

This document summarizes the key aspects of the EU4 Idea Group Randomizer web application.

## Project Goal
To provide a simple web application that helps users randomly select idea groups for Europa Universalis IV, adhering to specific in-game rules and providing thematic context.

## Technology Stack
*   **Backend:** Python 3.10.2 with FastAPI
*   **Frontend:** HTML, CSS, and JavaScript

## Core Functionality
1.  **Random Idea Suggestion:** Presents a randomly chosen EU4 idea group.
2.  **50% Rule Enforcement:** Prevents selection of an idea group category (ADM, DIP, MIL) if 50% or more of the already accepted idea groups belong to that category.
3.  **Thematic Slot Unlocks:** Displays a thematic name corresponding to the idea slot being filled (e.g., "National Ideas" for the first slot, "The Constitution" for the sixth).
4.  **Idea Tracking:** Keeps a running list of accepted idea groups.

## EU4 Specifics
*   **Idea Categories:** Administrative (ADM), Diplomatic (DIP), Military (MIL).
*   **Maximum Ideas:** A nation can select up to 8 idea groups.
*   **50% Rule:** If `N` ideas are taken, and `N/2` or more are of a specific category, no more ideas from that category can be chosen.
*   **Idea Slot Names (in order):**
    1.  National Ideas
    2.  Renaissance Thought
    3.  Modern Theocracy
    4.  Scientific Experimentation
    5.  National Sovereignty
    6.  The Constitution
    7.  Separation of Powers
    8.  Rights of Man

## Project Files
*   `main.py`: FastAPI backend server logic.
*   `index.html`: Frontend web page (HTML, CSS, JavaScript).
*   `ideas.json`: JSON data file containing all EU4 idea groups categorized by ADM, DIP, MIL.

## How to Run
1.  **Install Dependencies:** Ensure Python 3.10.2+ is installed. Then, install FastAPI and Uvicorn:
    ```bash
    python3 -m pip install fastapi uvicorn
    ```
2.  **Start Server:** Navigate to the project directory (`/Users/BradRhymer/Desktop/gemini/`) and run the server:
    ```bash
    python3 main.py &
    ```
    (Note: If encountering "address already in use" errors, ensure no other process is using port 8001. You may need to kill a previous instance or run `lsof -i :8001` to identify and terminate the process.)
3.  **Access App:** Open a web browser and navigate to `http://localhost:8001`.

## Current Status
The application should be fully functional, displaying thematic slot names and enforcing the 50% rule. Any issues should be debugged by running `python3 main.py` in the foreground to capture server output.
# Gemini-EU4-app

## Project Description

This is a simple web application designed to randomize Europa Universalis IV idea groups. The application was built interactively with the assistance of the Gemini CLI, based on user prompts and iterative debugging.

## Features

-   **Idea Group Randomization:** Provides a randomized suggestion for the next EU4 idea group.
-   **50% Rule Enforcement:** Adheres to the game's "50% rule" for idea group categories (ADM, DIP, MIL).
-   **Slot Unlock Text:** Displays flavor text for each idea slot as it's filled.
-   **Simple Web Interface:** A basic frontend to interact with the idea group selection.

## Setup and Running the Application

To run this application locally, follow these steps:

1.  **Navigate to the project directory:**

2.  **Install dependencies:**
    This project uses Python with FastAPI. Ensure you have `pip` installed.
    ```bash
    pip install fastapi uvicorn pydantic
    ```

3.  **Run the application:**
    ```bash
    python main.py
    ```

4.  **Access the application:**
    Open your web browser and go to `http://0.0.0.0:8001` (or `http://localhost:8001`).

## How it was built

This application was developed through a series of prompts and debugging sessions with the Gemini CLI. The Gemini CLI assisted in writing the Python backend (FastAPI), the frontend HTML and JavaScript, and resolved issues such as static file serving and API routing based on user-reported errors.
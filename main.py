import json
import random
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uvicorn
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Mount static files directory
@app.get("/")
async def read_root():
    return FileResponse("index.html")

app.mount("/static", StaticFiles(directory="static", html=True), name="static")

# Load idea groups from JSON
with open("ideas.json", "r") as f:
    IDEAS_DATA = json.load(f)

ALL_IDEAS = []
for category, names in IDEAS_DATA.items():
    for name in names:
        ALL_IDEAS.append({"name": name, "category": category})

# Define IdeaRequest BaseModel
class IdeaRequest(BaseModel):
    accepted_ideas: list[dict] = []
    is_landlocked: bool = False
    government_type: str = "default"

SLOT_UNLOCK_TEXTS = {
    1: "National Ideas",
    2: "Renaissance Thought",
    3: "Modern Theocracy",
    4: "Scientific Experimentation",
    5: "National Sovereignty",
    6: "The Constitution",
    7: "Separation of Powers",
    8: "Rights of Man"
}

@app.post("/api/next_idea")
async def get_next_idea(request: IdeaRequest):
    accepted_ideas = request.accepted_ideas
    num_accepted = len(accepted_ideas)
    current_slot = num_accepted + 1

    if current_slot > 8:
        return {"error": "All 8 idea slots are filled!"}

    slot_unlock_text = SLOT_UNLOCK_TEXTS.get(current_slot, "")

    # --- Determine available ideas ---
    # 1. Find all ideas that have not been accepted yet
    accepted_names = {idea['name'] for idea in accepted_ideas}
    available_ideas = [idea for idea in ALL_IDEAS if idea['name'] not in accepted_names]

    # Filter out Maritime and Naval ideas if landlocked
    if request.is_landlocked:
        available_ideas = [idea for idea in available_ideas if idea['name'] not in ["Maritime", "Naval"]]

    # Filter ideas based on government type
    if request.government_type == "republic_plutocracy":
        available_ideas = [idea for idea in available_ideas if idea['name'] != "Aristocratic"]
        # Ensure Plutocratic is available if it exists in ALL_IDEAS
        if not any(idea['name'] == "Plutocratic" for idea in available_ideas):
            plutocratic_idea = next((idea for idea in ALL_IDEAS if idea['name'] == "Plutocratic"), None)
            if plutocratic_idea: available_ideas.append(plutocratic_idea)
    elif request.government_type == "theocracy":
        available_ideas = [idea for idea in available_ideas if idea['name'] != "Aristocratic"]
        # Ensure Divine is available if it exists in ALL_IDEAS
        if not any(idea['name'] == "Divine" for idea in available_ideas):
            divine_idea = next((idea for idea in ALL_IDEAS if idea['name'] == "Divine"), None)
            if divine_idea: available_ideas.append(divine_idea)
    elif request.government_type == "indigenous":
        available_ideas = [idea for idea in available_ideas if idea['name'] != "Aristocratic"]
        # Ensure Indigenous is available if it exists in ALL_IDEAS
        if not any(idea['name'] == "Indigenous" for idea in available_ideas):
            indigenous_idea = next((idea for idea in ALL_IDEAS if idea['name'] == "Indigenous"), None)
            if indigenous_idea: available_ideas.append(indigenous_idea)
    elif request.government_type == "horde":
        available_ideas = [idea for idea in available_ideas if idea['name'] != "Aristocratic"]
        # Ensure Horde is available if it exists in ALL_IDEAS
        if not any(idea['name'] == "Horde" for idea in available_ideas):
            horde_idea = next((idea for idea in ALL_IDEAS if idea['name'] == "Horde"), None)
            if horde_idea: available_ideas.append(horde_idea)
    elif request.government_type == "monarchy": # Monarchy case, ensure Aristocratic is available
        if not any(idea['name'] == "Aristocratic" for idea in available_ideas):
            aristocratic_idea = next((idea for idea in ALL_IDEAS if idea['name'] == "Aristocratic"), None)
            if aristocratic_idea: available_ideas.append(aristocratic_idea)

    if not available_ideas:
        return {"error": "No more idea groups to choose from!"}

    # --- Apply the 50% rule ---
    if num_accepted > 0:
        category_counts = {"ADM": 0, "DIP": 0, "MIL": 0}
        for idea in accepted_ideas:
            if idea['category'] in category_counts:
                category_counts[idea['category']] += 1

        # Determine which categories are blocked
        blocked_categories = set()
        for category, count in category_counts.items():
            if count / num_accepted >= 0.5:
                blocked_categories.add(category)

        # Filter the available ideas pool
        if blocked_categories:
            potential_ideas = [idea for idea in available_ideas if idea['category'] not in blocked_categories]
            if not potential_ideas:
                 return {"error": "No valid idea groups available due to 50% rule."}
            chosen_idea = random.choice(potential_ideas)
        else:
            chosen_idea = random.choice(available_ideas)
    else:
        # No ideas accepted yet, choose from all
        chosen_idea = random.choice(available_ideas)

    chosen_idea['slot_unlock_text'] = slot_unlock_text
    return chosen_idea

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)

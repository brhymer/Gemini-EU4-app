console.log("Script loaded and running!");
let acceptedIdeas = [];
let currentSuggestion = null;

const newIdeaDisplay = document.getElementById('new-idea-display');
const acceptedIdeasList = document.getElementById('accepted-ideas-list');
const nextIdeaBtn = document.getElementById('next-idea-btn');
const isLandlockedCheckbox = document.getElementById('is-landlocked');
const governmentTypeRadios = document.querySelectorAll('input[name="government_type"]');

async function getNextIdea(currentIdeas, isLandlocked, governmentType) {
    console.log("getNextIdea called with:", currentIdeas, "Landlocked:", isLandlocked, "Government Type:", governmentType);
    try {
        const response = await fetch('/api/next_idea', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ accepted_ideas: currentIdeas, is_landlocked: isLandlocked, government_type: governmentType }),
        });
        console.log("Fetch response received:", response);
        if (!response.ok) {
            const error = await response.json();
            console.error("API Error response:", error);
            return { error: error.detail || 'Failed to get next idea' };
        }
        const data = await response.json();
        console.log("API Response JSON:", data);
        return data;
    } catch (error) {
        console.error("Error fetching next idea (catch block):", error);
        return { error: 'Network error or JSON parse error' };
    }
}

function render() {
    // Render accepted ideas
    acceptedIdeasList.innerHTML = '';
    acceptedIdeas.forEach(idea => {
        const li = document.createElement('li');
        li.textContent = `${idea.slot_unlock_text ? idea.slot_unlock_text + ': ' : ''}${idea.name} (${idea.category})`;
        acceptedIdeasList.appendChild(li);
    });

    // Render new suggestion
    if (currentSuggestion && currentSuggestion.error) {
        newIdeaDisplay.textContent = currentSuggestion.error;
        nextIdeaBtn.disabled = true;
    } else if (currentSuggestion) {
        console.log("API Response:", currentSuggestion);
        newIdeaDisplay.textContent = `${currentSuggestion.slot_unlock_text ? currentSuggestion.slot_unlock_text + ': ' : ''}${currentSuggestion.name} (${currentSuggestion.category})`;
    } else {
        newIdeaDisplay.textContent = 'Initializing...';
    }
}

nextIdeaBtn.addEventListener('click', async () => {
    if (currentSuggestion && !currentSuggestion.error) {
        acceptedIdeas.push(currentSuggestion);
    }
    const selectedGovernmentType = document.querySelector('input[name="government_type"]:checked').value;
    currentSuggestion = await getNextIdea(acceptedIdeas, isLandlockedCheckbox.checked, selectedGovernmentType);
    render();
});

isLandlockedCheckbox.addEventListener('change', async () => {
    acceptedIdeas = []; // Reset accepted ideas when landlocked status changes
    const selectedGovernmentType = document.querySelector('input[name="government_type"]:checked').value;
    currentSuggestion = await getNextIdea(acceptedIdeas, isLandlockedCheckbox.checked, selectedGovernmentType);
    render();
});

governmentTypeRadios.forEach(radio => {
    radio.addEventListener('change', async () => {
        acceptedIdeas = []; // Reset accepted ideas when government type changes
        const selectedGovernmentType = document.querySelector('input[name="government_type"]:checked').value;
        currentSuggestion = await getNextIdea(acceptedIdeas, isLandlockedCheckbox.checked, selectedGovernmentType);
        render();
    });
});

// Initial load
document.addEventListener('DOMContentLoaded', async () => {
    const selectedGovernmentType = document.querySelector('input[name="government_type"]:checked').value;
    currentSuggestion = await getNextIdea([], isLandlockedCheckbox.checked, selectedGovernmentType);
    render();
});
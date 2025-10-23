console.log("Script loaded and running!");
let acceptedIdeas = [];
let currentSuggestion = null;

const newIdeaDisplay = document.getElementById('new-idea-display');
const acceptedIdeasList = document.getElementById('accepted-ideas-list');
const nextIdeaBtn = document.getElementById('next-idea-btn');

async function getNextIdea(currentIdeas) {
    console.log("getNextIdea called with:", currentIdeas);
    try {
        const response = await fetch('/api/next_idea', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ accepted_ideas: currentIdeas }),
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
    currentSuggestion = await getNextIdea(acceptedIdeas);
    render();
});

// Initial load
document.addEventListener('DOMContentLoaded', async () => {
    currentSuggestion = await getNextIdea([]);
    render();
});
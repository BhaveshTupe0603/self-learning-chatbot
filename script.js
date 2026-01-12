const chatBox = document.getElementById('chat-box');
const userInput = document.getElementById('user-input');
const modeLabel = document.getElementById('mode-label');
const modeToggle = document.getElementById('mode-toggle');

let isTrainingMode = false;
let history = []; // Stores conversation context

function toggleMode() {
    isTrainingMode = modeToggle.checked;
    
    if (isTrainingMode) {
        modeLabel.innerText = "🎓 Training Mode";
        modeLabel.style.color = "#d4edda"; // Light green text
        userInput.placeholder = "Type a fact to teach me...";
    } else {
        modeLabel.innerText = "💬 Chat Mode";
        modeLabel.style.color = "white";
        userInput.placeholder = "Ask me a question...";
    }
}

function appendMessage(text, isUser) {
    const msgDiv = document.createElement('div');
    msgDiv.classList.add('message', isUser ? 'user-message' : 'bot-message');
    msgDiv.innerHTML = text;
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function handleSend() {
    const text = userInput.value.trim();
    if (!text) return;

    // 1. Display User Message
    appendMessage(text, true);
    userInput.value = '';

    // 2. Show Loading Indicator
    const loadingDiv = document.createElement('div');
    loadingDiv.classList.add('message', 'bot-message');
    loadingDiv.innerText = isTrainingMode ? "Memorizing..." : "Thinking...";
    loadingDiv.id = "loading";
    chatBox.appendChild(loadingDiv);

    // 3. Select Endpoint (Training vs Chatting)
    // We use 127.0.0.1 to avoid Windows localhost issues
    const endpoint = isTrainingMode 
        ? 'http://127.0.0.1:3000/teach' 
        : 'http://127.0.0.1:3000/chat';

    const payload = isTrainingMode 
        ? { fact: text } 
        : { message: text, history: history };

    try {
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();
        
        // Remove loading and show reply
        document.getElementById('loading').remove();
        appendMessage(data.reply, false);

        // Update History only in Chat Mode
        if (!isTrainingMode) {
            history.push({ role: "user", content: text });
            history.push({ role: "assistant", content: data.reply });
        }

    } catch (error) {
        if(document.getElementById('loading')) document.getElementById('loading').remove();
        appendMessage("❌ Error: Could not connect to server.", false);
        console.error(error);
    }
}

function handleEnter(event) {
    if (event.key === 'Enter') handleSend();
}
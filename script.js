const chatContainer = document.getElementById('chat-container');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const uploadBtn = document.getElementById('upload-btn');
const fileInput = document.getElementById('file-input');
const micBtn = document.getElementById('mic-btn');

// Splash Screen Logic
window.addEventListener('load', () => {
    const splash = document.getElementById('splash-screen');
    const appContainer = document.querySelector('.app-container');

    // Ensure app is hidden initially
    appContainer.style.opacity = '0';
    appContainer.style.transition = 'opacity 1s ease-in';

    setTimeout(() => {
        splash.style.opacity = '0';
        appContainer.style.opacity = '1'; // Fade in app

        setTimeout(() => {
            splash.style.display = 'none';
        }, 800); // Wait for splash fade out
    }, 2500); // Show for 2.5 seconds
});

// UI Elements
const sidebar = document.getElementById('sidebar');
const menuBtn = document.getElementById('menu-btn');
const closeSidebarBtn = document.getElementById('close-sidebar');
const settingsBtn = document.getElementById('settings-btn');
const settingsModal = document.getElementById('settings-modal');
const closeSettingsBtn = document.getElementById('close-settings');
const themeSelect = document.getElementById('theme-select');
const voiceSelect = document.getElementById('voice-select');
const ttsToggle = document.getElementById('tts-toggle');
const testVoiceBtn = document.getElementById('test-voice-btn');
const historyList = document.getElementById('history-list');
const clearHistoryBtn = document.getElementById('clear-history-btn');

const API_URL = 'http://localhost:8000';

const companionBtn = document.getElementById('companion-btn');

// State
let ttsEnabled = false;
let selectedVoice = null;
let companionMode = false;

// --- UI Event Listeners ---

// Companion Mode
companionBtn.addEventListener('click', () => {
    companionMode = !companionMode;
    document.body.classList.toggle('companion-mode');

    if (companionMode) {
        const msg = addMessage("Companion Mode Activated. I'm listening...", 'ai');
        setTimeout(() => { if (msg) msg.remove(); }, 2000);
        // In a real app, this might enable continuous listening or a different UI
    } else {
        const msg = addMessage("Companion Mode Deactivated.", 'ai');
        setTimeout(() => { if (msg) msg.remove(); }, 2000);
    }
});

// Sidebar
menuBtn.addEventListener('click', () => sidebar.classList.toggle('active'));
closeSidebarBtn.addEventListener('click', () => sidebar.classList.remove('active'));

// Settings Modal
settingsBtn.addEventListener('click', () => settingsModal.classList.add('active'));
closeSettingsBtn.addEventListener('click', () => settingsModal.classList.remove('active'));
settingsModal.addEventListener('click', (e) => {
    if (e.target === settingsModal) settingsModal.classList.remove('active');
});

// Theme Switcher
themeSelect.addEventListener('change', (e) => {
    document.body.setAttribute('data-theme', e.target.value);
    localStorage.setItem('theme', e.target.value);
});

// Load saved theme
const savedTheme = localStorage.getItem('theme') || 'default';
document.body.setAttribute('data-theme', savedTheme);
themeSelect.value = savedTheme;

// Neon Toggle
const neonToggle = document.getElementById('neon-toggle');
const savedNeon = localStorage.getItem('neon') === 'true';
if (savedNeon) {
    document.body.classList.add('neon-enabled');
    neonToggle.checked = true;
}

neonToggle.addEventListener('change', (e) => {
    if (e.target.checked) {
        document.body.classList.add('neon-enabled');
        localStorage.setItem('neon', 'true');
    } else {
        document.body.classList.remove('neon-enabled');
        localStorage.setItem('neon', 'false');
    }
});

// System Prompt & Temperature
const systemPromptInput = document.getElementById('system-prompt');
const tempSlider = document.getElementById('temp-slider');
const tempValue = document.getElementById('temp-value');

// Load saved values
const savedSystemPrompt = localStorage.getItem('systemPrompt') || "You are a helpful AI assistant. Answer concisely.";
const savedTemp = localStorage.getItem('temperature') || "0.7";

systemPromptInput.value = savedSystemPrompt;
tempSlider.value = savedTemp;
tempValue.textContent = savedTemp;

// Listeners
systemPromptInput.addEventListener('input', (e) => {
    localStorage.setItem('systemPrompt', e.target.value);
});

tempSlider.addEventListener('input', (e) => {
    tempValue.textContent = e.target.value;
    localStorage.setItem('temperature', e.target.value);
});

// --- Text to Speech ---

function loadVoices() {
    const voices = speechSynthesis.getVoices();
    voiceSelect.innerHTML = '<option value="">Default</option>';
    voices.forEach(voice => {
        const option = document.createElement('option');
        option.value = voice.name;
        option.textContent = `${voice.name} (${voice.lang})`;
        voiceSelect.appendChild(option);
    });
}

speechSynthesis.onvoiceschanged = loadVoices;
loadVoices();

voiceSelect.addEventListener('change', (e) => {
    const voices = speechSynthesis.getVoices();
    selectedVoice = voices.find(v => v.name === e.target.value);
});

ttsToggle.addEventListener('change', (e) => {
    ttsEnabled = e.target.checked;
});

testVoiceBtn.addEventListener('click', () => {
    speak("Hello! This is how I sound.");
});

function speak(text) {
    if (!ttsEnabled) return;

    // Cancel current speech
    speechSynthesis.cancel();

    const utterance = new SpeechSynthesisUtterance(text);
    if (selectedVoice) utterance.voice = selectedVoice;
    speechSynthesis.speak(utterance);
}

// --- Chat History ---

async function loadHistory() {
    try {
        const response = await fetch(`${API_URL}/history`);
        const chats = await response.json();

        historyList.innerHTML = '';

        // Group by user messages for the list
        // This is a simple view, ideally we'd group by conversation ID
        // For now, we just show the user prompts as clickable items
        chats.forEach(chat => {
            if (chat.role === 'user') {
                const item = document.createElement('div');
                item.className = 'history-item';
                item.textContent = chat.content.substring(0, 30) + (chat.content.length > 30 ? '...' : '');
                item.addEventListener('click', () => {
                    // In a real app, this would load that specific conversation
                    // For now, let's just populate the input
                    userInput.value = chat.content;
                    sidebar.classList.remove('active');
                });
                historyList.appendChild(item);
            }
        });
    } catch (error) {
        console.error("Failed to load history", error);
    }
}

console.log("Clear History Button:", clearHistoryBtn);

if (clearHistoryBtn) {
    clearHistoryBtn.addEventListener('click', async () => {
        console.log("Clear History Clicked");
        // Use window.confirm explicitly to avoid any scope issues
        if (window.confirm("Are you sure you want to clear all history?")) {
            console.log("Clear History Confirmed");
            try {
                const response = await fetch(`${API_URL}/history`, { method: 'DELETE' });
                if (response.ok) {
                    console.log("History Cleared on Backend");
                    loadHistory();
                    // Reset chat container content safely
                    if (chatContainer) {
                        chatContainer.innerHTML = `
                            <div id="welcome-text" class="welcome-text">
                                Hi, Have a Nice Day
                            </div>
                        `;
                    }
                } else {
                    console.error("Failed to clear history on backend");
                    alert("Failed to clear history. Please check the server.");
                }
            } catch (error) {
                console.error("Error clearing history:", error);
                alert("Error connecting to server.");
            }
        } else {
            console.log("Clear History Cancelled");
        }
    });
} else {
    console.error("Clear History Button NOT FOUND in DOM");
}

// Load history on start
loadHistory();

// --- Core Chat Logic ---

// File Upload Handling
uploadBtn.addEventListener('click', () => fileInput.click());

fileInput.addEventListener('change', async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append('file', file);

    // Show uploading state
    addMessage(`Uploading ${file.name}...`, 'user');

    try {
        const response = await fetch(`${API_URL}/upload`, {
            method: 'POST',
            body: formData
        });
        const data = await response.json();

        // Add file context to input
        let context = `[Attached file: ${data.filename}]\n`;
        if (data.extracted_text) {
            context += `Content: ${data.extracted_text}\n\n`;
        }
        userInput.value = context + userInput.value;
        userInput.focus();

        addMessage(`File uploaded: ${data.filename}`, 'ai');
    } catch (error) {
        console.error('Upload failed:', error);
        addMessage('Upload failed.', 'ai');
    }
});

// Voice Input Handling
let recognition;
if ('webkitSpeechRecognition' in window) {
    recognition = new webkitSpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;

    recognition.onstart = () => {
        micBtn.classList.add('recording');
    };

    recognition.onend = () => {
        micBtn.classList.remove('recording');
    };

    recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        userInput.value += (userInput.value ? ' ' : '') + transcript;
        userInput.focus();
    };

    micBtn.addEventListener('click', () => {
        if (micBtn.classList.contains('recording')) {
            recognition.stop();
        } else {
            recognition.start();
        }
    });
} else {
    micBtn.style.display = 'none';
    console.log('Speech recognition not supported');
}

// Auto-resize textarea
userInput.addEventListener('input', function () {
    this.style.height = 'auto';
    this.style.height = (this.scrollHeight) + 'px';
    if (this.value === '') this.style.height = 'auto';
});

// Handle Enter key
userInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

sendBtn.addEventListener('click', sendMessage);

async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    // Clear input
    userInput.value = '';
    userInput.style.height = 'auto';

    // Hide welcome text
    const welcomeText = document.getElementById('welcome-text');
    if (welcomeText) welcomeText.style.display = 'none';

    // Add user message
    addMessage(text, 'user');

    // Show typing indicator
    const typingId = addTypingIndicator();

    try {
        const response = await fetch(`${API_URL}/generate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                prompt: text,
                system_prompt: systemPromptInput.value,
                max_new_tokens: 128,
                temperature: parseFloat(tempSlider.value),
                top_p: 0.9,
                top_k: 50,
                repetition_penalty: 1.1,
                session_id: "user-session-1" // Placeholder for now
            })
        });

        if (!response.ok) throw new Error('API Error');

        const data = await response.json();

        // Remove typing indicator
        removeMessage(typingId);

        // Add AI response
        let aiText = data.generated_text;
        if (aiText.startsWith(text)) {
            aiText = aiText.substring(text.length).trim();
        }

        addMessage(aiText, 'ai');
        speak(aiText); // TTS
        loadHistory(); // Refresh history

    } catch (error) {
        removeMessage(typingId);
        addMessage("Sorry, I encountered an error connecting to the model.", 'ai');
        console.error(error);
    }
}

function scrollToBottom() {
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

function addMessage(text, sender) {
    const div = document.createElement('div');
    div.className = `message ${sender}`;

    const inner = document.createElement('div');
    inner.className = 'message-inner';

    const avatar = document.createElement('div');
    avatar.className = 'avatar';
    avatar.textContent = sender === 'ai' ? '🤖' : '👤';

    const content = document.createElement('div');
    content.className = 'message-content';

    // Simple markdown parsing (bold, code blocks) could go here
    // For now just text
    content.innerText = text;

    inner.appendChild(avatar);
    inner.appendChild(content);
    div.appendChild(inner);

    chatContainer.appendChild(div);
    scrollToBottom();
    return div;
}

function addTypingIndicator() {
    const id = 'typing-' + Date.now();
    const div = document.createElement('div');
    div.className = 'message ai';
    div.id = id;

    const inner = document.createElement('div');
    inner.className = 'message-inner';

    const avatar = document.createElement('div');
    avatar.className = 'avatar';
    avatar.textContent = '🤖';

    const content = document.createElement('div');
    content.className = 'message-content';
    content.style.fontStyle = 'italic';
    content.textContent = 'Thinking...';

    inner.appendChild(avatar);
    inner.appendChild(content);
    div.appendChild(inner);

    chatContainer.appendChild(div);
    scrollToBottom();
    return id;
}

function removeMessage(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

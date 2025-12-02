
css_content = """:root {
    /* ChatGPT-like Dark Theme Colors (Default) */
    --sidebar-bg: #202123;
    --main-bg: #343541;
    --chat-bg: #343541;
    --user-msg-bg: #343541;
    --ai-msg-bg: #444654;
    --text-primary: #ececf1;
    --text-secondary: #c5c5d2;
    --input-bg: #40414f;
    --border-color: #565869;
    --hover-bg: #2a2b32;
    --primary-accent: #10a37f;
    /* ChatGPT Green */
}

/* Theme Definitions */
[data-theme="midnight"] {
    --sidebar-bg: #000000;
    --main-bg: #0f0f0f;
    --chat-bg: #0f0f0f;
    --user-msg-bg: #0f0f0f;
    --ai-msg-bg: #1a1a1a;
    --text-primary: #e0e0e0;
    --text-secondary: #a0a0a0;
    --input-bg: #1a1a1a;
    --border-color: #333;
    --hover-bg: #333;
    --primary-accent: #6366f1;
    /* Indigo */
}

[data-theme="ocean"] {
    --sidebar-bg: #0f172a;
    --main-bg: #1e293b;
    --chat-bg: #1e293b;
    --user-msg-bg: #1e293b;
    --ai-msg-bg: #334155;
    --text-primary: #f1f5f9;
    --text-secondary: #94a3b8;
    --input-bg: #334155;
    --border-color: #475569;
    --hover-bg: #475569;
    --primary-accent: #38bdf8;
    /* Sky Blue */
}

[data-theme="forest"] {
    --sidebar-bg: #14532d;
    --main-bg: #1a2e05;
    --chat-bg: #1a2e05;
    --user-msg-bg: #1a2e05;
    --ai-msg-bg: #365314;
    --text-primary: #ecfccb;
    --text-secondary: #bef264;
    --input-bg: #365314;
    --border-color: #4d7c0f;
    --hover-bg: #4d7c0f;
    --primary-accent: #84cc16;
    /* Lime */
}

[data-theme="sunset"] {
    --sidebar-bg: #450a0a;
    --main-bg: #2a0a0a;
    --chat-bg: #2a0a0a;
    --user-msg-bg: #2a0a0a;
    --ai-msg-bg: #5b21b6;
    --text-primary: #fef2f2;
    --text-secondary: #fecaca;
    --input-bg: #7f1d1d;
    --border-color: #991b1b;
    --hover-bg: #991b1b;
    --primary-accent: #f43f5e;
    /* Rose */
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'Söhne', 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif;
}

html,
body {
    height: 100%;
    width: 100%;
    overflow: hidden;
    /* Prevent body scroll */
}

body {
    background-color: var(--main-bg);
    color: var(--text-primary);
    display: flex;
}

/* App Container - The main wrapper */
.app-container {
    display: flex;
    width: 100%;
    height: 100%;
    flex-direction: row;
}

/* Sidebar */
.sidebar {
    width: 260px;
    background-color: var(--sidebar-bg);
    display: flex;
    flex-direction: column;
    border-right: 1px solid rgba(255, 255, 255, 0.1);
    transition: width 0.3s ease, transform 0.3s ease;
    flex-shrink: 0;
    z-index: 50;
    height: 100%;
    overflow: hidden;
}

/* Desktop Sidebar Toggling (Collapsed State) */
@media (min-width: 769px) {
    .sidebar.active {
        width: 0;
        border: none;
    }
}

.sidebar-header {
    padding: 15px;
}

.new-chat-btn {
    display: flex;
    align-items: center;
    gap: 10px;
    width: 100%;
    padding: 12px;
    border: 1px solid var(--border-color);
    border-radius: 6px;
    background: transparent;
    color: var(--text-primary);
    cursor: pointer;
    transition: background 0.2s;
    font-size: 0.9rem;
}

.new-chat-btn:hover {
    background-color: var(--hover-bg);
}

.history-list {
    flex: 1;
    overflow-y: auto;
    padding: 10px;
    display: flex;
    flex-direction: column;
    gap: 5px;
}

.history-item {
    padding: 12px;
    border-radius: 6px;
    cursor: pointer;
    color: var(--text-primary);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    font-size: 0.9rem;
}

.history-item:hover {
    background-color: var(--hover-bg);
}

.sidebar-footer {
    padding: 15px;
    border-top: 1px solid var(--border-color);
}

/* Main Content Area */
.main-content {
    flex: 1;
    display: flex;
    flex-direction: column;
    background-color: var(--main-bg);
    position: relative;
    height: 100%;
    min-width: 0;
    /* Prevent flex overflow */
}

/* Header */
.chat-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 20px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    height: 60px;
    flex-shrink: 0;
    /* Don't shrink */
    background-color: var(--main-bg);
    z-index: 10;
}

.header-left,
.header-right {
    display: flex;
    align-items: center;
    gap: 15px;
}

.icon-btn {
    background: transparent;
    border: none;
    color: var(--text-secondary);
    cursor: pointer;
    padding: 8px;
    border-radius: 6px;
    font-size: 1.2rem;
    transition: background 0.2s, color 0.2s;
}

.icon-btn:hover {
    background-color: var(--hover-bg);
    color: var(--text-primary);
}

.model-selector {
    font-weight: 600;
    color: var(--text-primary);
}

/* Chat Container - The scrollable area */
.chat-container {
    flex: 1;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    scroll-behavior: smooth;
    padding: 30px;
    width: 100%;
    border-bottom: 1px solid rgba(0, 0, 0, 0.05);
}

/* Welcome Text - Centered in Viewport */
.welcome-text {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    font-size: 3rem;
    font-weight: 700;
    text-align: center;
    color: var(--text-primary);
    opacity: 0.9;
    pointer-events: none;
    z-index: 0;
    width: 100%;

    /* Neon Text Effect */
    text-shadow:
        0 0 10px var(--primary-accent),
        0 0 20px var(--primary-accent),
        0 0 40px var(--primary-accent);
}

.message.ai {
    background-color: var(--ai-msg-bg);
}

.message.user {
    background-color: var(--user-msg-bg);
}

.message-inner {
    max-width: 900px;
    /* Wide but readable */
    margin: 0 auto;
    display: flex;
    gap: 25px;
    width: 100%;
}

.avatar {
    width: 36px;
    height: 36px;
    border-radius: 4px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    font-size: 1.2rem;
}

.message.user .avatar {
    background-color: #5436DA;
    color: white;
}

.message.ai .avatar {
    background-color: var(--primary-accent);
    color: white;
}

.message-content {
    flex: 1;
    line-height: 1.6;
    font-size: 1.05rem;
    overflow-wrap: break-word;
}

/* Input Area - Sticky at bottom */
.input-area {
    padding: 20px;
    background-image: linear-gradient(180deg, rgba(53, 55, 64, 0), var(--main-bg) 20%);
    background-color: var(--main-bg);
    flex-shrink: 0;
    width: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
}

.input-wrapper {
    width: 100%;
    max-width: 900px;
    /* Match message width */
    background-color: var(--input-bg);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    box-shadow: 0 0 15px rgba(0, 0, 0, 0.1);
    display: flex;
    align-items: flex-end;
    padding: 12px;
    gap: 12px;
    transition: all 0.3s ease;
}

.input-wrapper:focus-within {
    border-color: var(--text-secondary);
    box-shadow: 0 0 20px rgba(0, 0, 0, 0.2);
}

/* Neon Effect (Conditional) */
body.neon-enabled .input-wrapper {
    border-color: var(--primary-accent);
    box-shadow: 0 0 15px var(--primary-accent), inset 0 0 5px rgba(0, 0, 0, 0.1);
}

body.neon-enabled .input-wrapper:focus-within {
    box-shadow: 0 0 30px var(--primary-accent), inset 0 0 10px rgba(0, 0, 0, 0.1);
}

textarea {
    flex: 1;
    background: transparent;
    border: none;
    color: var(--text-primary);
    resize: none;
    max-height: 200px;
    padding: 4px 0;
    font-size: 1rem;
    outline: none;
    line-height: 1.5;
}

.input-actions {
    display: flex;
    gap: 8px;
    align-items: center;
}

.send-btn {
    background-color: var(--primary-accent);
    color: white;
    border: none;
    border-radius: 6px;
    padding: 8px 12px;
    cursor: pointer;
    transition: opacity 0.2s;
    display: flex;
    align-items: center;
    justify-content: center;
}

.send-btn:hover {
    opacity: 0.9;
}

/* Modal */
.modal {
    display: none;
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.6);
    z-index: 1000;
    align-items: center;
    justify-content: center;
    backdrop-filter: blur(2px);
}

.modal.active {
    display: flex;
}

.modal-content {
    background-color: var(--main-bg);
    padding: 25px;
    border-radius: 12px;
    width: 450px;
    border: 1px solid var(--border-color);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
}

.modal-header {
    display: flex;
    justify-content: space-between;
    margin-bottom: 25px;
    align-items: center;
}

.setting-item {
    margin-bottom: 20px;
}

.setting-item label {
    display: block;
    margin-bottom: 8px;
    color: var(--text-primary);
    font-weight: 500;
}

select {
    width: 100%;
    padding: 10px;
    background-color: var(--input-bg);
    color: var(--text-primary);
    border-radius: 6px;
    outline: none;
}

/* Mobile Responsiveness */
@media (max-width: 768px) {
    .sidebar {
        position: absolute;
        height: 100%;
        transform: translateX(-100%);
        box-shadow: 5px 0 15px rgba(0, 0, 0, 0.3);
    }

    .sidebar.active {
        transform: translateX(0);
    }

    .message-inner,
    .input-wrapper {
        max-width: 100%;
    }

    .welcome-text {
        font-size: 2rem;
    }
}

/* Splash Screen */
#splash-screen {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: #000;
    z-index: 9999;
    display: flex;
    justify-content: center;
    align-items: center;
    transition: opacity 0.8s ease-out;
}

.splash-content {
    text-align: center;
}

.splash-logo {
    font-size: 3.5rem;
    font-weight: 900;
    letter-spacing: 4px;
    color: #fff;
    text-transform: uppercase;
    text-shadow:
        0 0 10px #fff,
        0 0 20px #fff,
        0 0 40px #0ff,
        0 0 70px #0ff,
        0 0 80px #0ff,
        0 0 100px #0ff;
    animation: pulse-neon 1.5s infinite alternate;
    margin-bottom: 20px;
}

.splash-loader {
    width: 50px;
    height: 4px;
    background: linear-gradient(90deg, transparent, #00ffff, transparent);
    background-size: 200% 100%;
    animation: loading-scan 1.5s linear infinite;
    margin: 0 auto;
    border-radius: 2px;
}

@keyframes pulse-neon {
    from {
        text-shadow: 0 0 10px rgba(255, 255, 255, 0.5),
            0 0 20px rgba(255, 255, 255, 0.3),
            0 0 30px rgba(0, 255, 255, 0.5),
            0 0 40px rgba(0, 255, 255, 0.3);
        opacity: 0.8;
    }

    to {
        text-shadow: 0 0 20px rgba(255, 255, 255, 0.8),
            0 0 30px rgba(255, 255, 255, 0.5),
            0 0 40px rgba(0, 255, 255, 0.8),
            0 0 50px rgba(0, 255, 255, 0.5),
            0 0 60px rgba(0, 255, 255, 0.3);
        opacity: 1;
    }
}

@keyframes loading-scan {
    0% {
        background-position: 200% 0;
    }

    100% {
        background-position: -200% 0;
    }
}
"""

with open('c:/Users/marim/Music/New folder/style.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

print("Successfully restored style.css")

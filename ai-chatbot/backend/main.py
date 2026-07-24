"""
FastAPI backend for the AI Chatbot application with Resume Analysis.
Serves both API and frontend from a single server.
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from chatbot import get_chatbot
from resume_analyzer import get_analyzer
import uvicorn

app = FastAPI(
    title="AI Chatbot API",
    description="Local AI-powered chatbot with Resume Analysis",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    status: str = "success"


class ResumeAnalysisRequest(BaseModel):
    resume_text: str = None


@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    """Serve the main HTML page with chat and resume analysis."""
    html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Chatbot + Resume Analyzer</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @keyframes slideIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
        .message-enter { animation: slideIn 0.3s ease-out; }
        @keyframes bounce { 0%, 60%, 100% { transform: translateY(0); } 30% { transform: translateY(-8px); } }
        .typing-dot { animation: bounce 1.4s infinite ease-in-out both; }
        .typing-dot:nth-child(1) { animation-delay: -0.32s; }
        .typing-dot:nth-child(2) { animation-delay: -0.16s; }
        ::-webkit-scrollbar { width: 8px; }
        ::-webkit-scrollbar-track { background: #f1f5f9; border-radius: 4px; }
        ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 4px; }
        ::-webkit-scrollbar-thumb:hover { background: #94a3b8; }
        .tab-active { background: #3b82f6; color: white; }
        .tab-inactive { background: #f3f4f6; color: #6b7280; }
        @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
        .animate-pulse { animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite; }
    </style>
</head>
<body class="min-h-screen bg-gradient-to-br from-slate-100 via-blue-50 to-purple-50">
    <!-- Header -->
    <header class="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-10">
        <div class="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
            <div class="flex items-center space-x-3">
                <div class="w-10 h-10 bg-gradient-to-br from-purple-500 to-pink-500 rounded-full flex items-center justify-center text-white">
                    <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                        <rect x="3" y="11" width="18" height="10" rx="2"></rect>
                        <circle cx="12" cy="5" r="2"></circle>
                        <path d="M12 7v4"></path>
                    </svg>
                </div>
                <div>
                    <h1 class="text-xl font-bold text-gray-800">AI Chatbot + Resume Analyzer</h1>
                    <p class="text-xs text-gray-500">Powered by DialoGPT + ATS Analysis</p>
                </div>
            </div>
            <div class="flex items-center space-x-2">
                <button onclick="switchTab('chat')" id="chatTab" class="tab-active px-4 py-2 rounded-lg font-medium transition-all">
                    💬 Chat
                </button>
                <button onclick="switchTab('resume')" id="resumeTab" class="tab-inactive px-4 py-2 rounded-lg font-medium transition-all">
                    📄 Resume Analyzer
                </button>
            </div>
        </div>
    </header>

    <!-- Main Content -->
    <main class="max-w-6xl mx-auto px-4 py-6">
        <!-- Chat Tab -->
        <div id="chatTabContent" class="block">
            <div class="bg-white rounded-2xl shadow-xl overflow-hidden border border-gray-100">
                <div id="messages" class="h-[500px] overflow-y-auto px-4 py-6 bg-gradient-to-b from-gray-50 to-white">
                    <div id="welcome" class="flex flex-col items-center justify-center h-full text-center px-4">
                        <div class="w-24 h-24 bg-gradient-to-br from-purple-500 to-pink-500 rounded-full flex items-center justify-center mb-6 animate-pulse">
                            <svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
                                <rect x="3" y="11" width="18" height="10" rx="2"></rect>
                                <circle cx="12" cy="5" r="2"></circle>
                                <path d="M12 7v4"></path>
                            </svg>
                        </div>
                        <h2 class="text-2xl font-bold text-gray-800 mb-2">Welcome to AI Chatbot</h2>
                        <p class="text-gray-500 max-w-md">I'm powered by AI and can have conversations with you. Start typing a message below!</p>
                        <div class="mt-6 grid grid-cols-2 gap-3 text-sm">
                            <div class="bg-white px-4 py-2 rounded-lg shadow-sm border border-gray-100">💬 Natural conversations</div>
                            <div class="bg-white px-4 py-2 rounded-lg shadow-sm border border-gray-100">🧠 Context-aware responses</div>
                            <div class="bg-white px-4 py-2 rounded-lg shadow-sm border border-gray-100">🔒 Runs locally</div>
                            <div class="bg-white px-4 py-2 rounded-lg shadow-sm border border-gray-100">⚡ Fast responses</div>
                        </div>
                    </div>
                    <div id="chatContainer"></div>
                </div>
                <div id="chatError" class="mx-4 mb-4 p-3 bg-red-50 border border-red-200 rounded-lg text-red-700 text-sm flex items-center space-x-2" style="display: none;">
                    <span id="chatErrorText"></span>
                </div>
                <form id="chatForm" class="p-4 bg-white border-t border-gray-100">
                    <div class="flex items-center space-x-3">
                        <input type="text" id="messageInput" placeholder="Type your message..." 
                            class="flex-1 px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all">
                        <button type="submit" id="sendBtn" 
                            class="px-6 py-3 bg-gradient-to-r from-blue-500 to-blue-600 text-white rounded-xl font-medium hover:from-blue-600 hover:to-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition-all flex items-center space-x-2">
                            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                                <line x1="22" y1="2" x2="11" y2="13"></line>
                                <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
                            </svg>
                            <span class="hidden sm:inline">Send</span>
                        </button>
                    </div>
                    <p class="text-xs text-gray-400 mt-2 text-center">Press Enter to send • AI responses may take a moment</p>
                </form>
            </div>
        </div>

        <!-- Resume Analyzer Tab -->
        <div id="resumeTabContent" class="hidden">
            <div class="grid md:grid-cols-2 gap-6">
                <!-- Input Section -->
                <div class="bg-white rounded-2xl shadow-xl p-6 border border-gray-100">
                    <h2 class="text-xl font-bold text-gray-800 mb-4">📄 Resume Input</h2>
                    <textarea id="resumeInput" placeholder="Paste your resume text here... or leave empty to use sample resume" 
                        class="w-full h-64 px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
                        rows="12"></textarea>
                    <div class="mt-4 flex space-x-3">
                        <button onclick="analyzeResume()" id="analyzeBtn"
                            class="flex-1 px-6 py-3 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-xl font-medium hover:from-purple-600 hover:to-pink-600 focus:outline-none focus:ring-2 focus:ring-purple-500 transition-all flex items-center justify-center space-x-2">
                            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                                <polyline points="14 2 14 8 20 8"></polyline>
                                <line x1="16" y1="13" x2="8" y2="13"></line>
                                <line x1="16" y1="17" x2="8" y2="17"></line>
                            </svg>
                            <span>Analyze Resume</span>
                        </button>
                        <button onclick="loadSample()" 
                            class="px-6 py-3 bg-gray-100 text-gray-700 rounded-xl font-medium hover:bg-gray-200 transition-all">
                            Load Sample
                        </button>
                    </div>
                    <div id="resumeError" class="mt-4 p-3 bg-red-50 border border-red-200 rounded-lg text-red-700 text-sm" style="display: none;"></div>
                </div>

                <!-- Results Section -->
                <div class="bg-white rounded-2xl shadow-xl p-6 border border-gray-100">
                    <div class="flex items-center justify-between mb-4">
                        <h2 class="text-xl font-bold text-gray-800">📊 Analysis Report</h2>
                        <button onclick="exportReport()" class="text-sm text-blue-500 hover:text-blue-700">📥 Export</button>
                    </div>
                    <div id="analysisResults" class="h-[500px] overflow-y-auto pr-2">
                        <div class="text-center text-gray-400 py-20">
                            <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" class="mx-auto mb-4 opacity-50">
                                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                                <polyline points="14 2 14 8 20 8"></polyline>
                            </svg>
                            <p>Click "Analyze Resume" to generate report</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <!-- Footer -->
    <footer class="mt-8 text-center text-sm text-gray-500 pb-8">
        <p>Built with FastAPI + DialoGPT + ATS Analyzer • Runs 100% locally</p>
    </footer>

    <script>
        // Tab switching
        let currentTab = 'chat';
        function switchTab(tab) {
            currentTab = tab;
            document.getElementById('chatTabContent').classList.toggle('hidden', tab !== 'chat');
            document.getElementById('resumeTabContent').classList.toggle('hidden', tab !== 'resume');
            document.getElementById('chatTab').className = tab === 'chat' ? 'tab-active px-4 py-2 rounded-lg font-medium transition-all' : 'tab-inactive px-4 py-2 rounded-lg font-medium transition-all';
            document.getElementById('resumeTab').className = tab === 'resume' ? 'tab-active px-4 py-2 rounded-lg font-medium transition-all' : 'tab-inactive px-4 py-2 rounded-lg font-medium transition-all';
        }

        // Chat functionality
        const messagesContainer = document.getElementById('chatContainer');
        const welcomeScreen = document.getElementById('welcome');
        const messageInput = document.getElementById('messageInput');
        const sendBtn = document.getElementById('sendBtn');
        const chatError = document.getElementById('chatError');
        const chatErrorText = document.getElementById('chatErrorText');
        const chatForm = document.getElementById('chatForm');

        let messages = JSON.parse(localStorage.getItem('chatHistory') || '[]');
        let isLoading = false;

        function formatTimestamp() {
            return new Date().toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
        }

        function saveMessages() {
            if (messages.length > 0) localStorage.setItem('chatHistory', JSON.stringify(messages));
        }

        function scrollToBottom() {
            const container = document.getElementById('messages');
            container.scrollTop = container.scrollHeight;
        }

        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }

        function createMessageElement(message) {
            const isUser = message.sender === 'user';
            const div = document.createElement('div');
            div.className = `flex items-end space-x-2 mb-4 message-enter ${isUser ? 'flex-row-reverse space-x-reverse' : ''}`;
            div.innerHTML = `
                <div class="flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${isUser ? 'bg-blue-500 text-white' : 'bg-gradient-to-br from-purple-500 to-pink-500 text-white'}">
                    ${isUser ? 
                        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>' :
                        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><rect x="3" y="11" width="18" height="10" rx="2"></rect><circle cx="12" cy="5" r="2"></circle><path d="M12 7v4"></path></svg>'}
                </div>
                <div class="max-w-[70%] px-4 py-3 rounded-2xl ${isUser ? 'bg-blue-500 text-white rounded-br-md' : 'bg-white text-gray-800 shadow-md rounded-bl-md border border-gray-100'}">
                    <p class="text-sm leading-relaxed whitespace-pre-wrap">${escapeHtml(message.text)}</p>
                    <span class="text-xs mt-1 block ${isUser ? 'text-blue-100' : 'text-gray-400'}">${message.timestamp}</span>
                </div>
            `;
            return div;
        }

        function renderMessages() {
            messagesContainer.innerHTML = '';
            if (messages.length === 0) {
                welcomeScreen.style.display = 'flex';
            } else {
                welcomeScreen.style.display = 'none';
                messages.forEach(msg => messagesContainer.appendChild(createMessageElement(msg)));
                scrollToBottom();
            }
        }

        function showTypingIndicator() {
            const div = document.createElement('div');
            div.id = 'typingIndicator';
            div.className = 'flex items-end space-x-2 mb-4';
            div.innerHTML = `
                <div class="w-8 h-8 rounded-full bg-gradient-to-br from-purple-500 to-pink-500 flex items-center justify-center text-white">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><rect x="3" y="11" width="18" height="10" rx="2"></rect><circle cx="12" cy="5" r="2"></circle><path d="M12 7v4"></path></svg>
                </div>
                <div class="bg-white shadow-md rounded-2xl rounded-bl-md border border-gray-100">
                    <div class="flex items-center space-x-1 px-4 py-3">
                        <div class="w-2 h-2 bg-gray-400 rounded-full typing-dot"></div>
                        <div class="w-2 h-2 bg-gray-400 rounded-full typing-dot"></div>
                        <div class="w-2 h-2 bg-gray-400 rounded-full typing-dot"></div>
                    </div>
                </div>
            `;
            messagesContainer.appendChild(div);
            scrollToBottom();
        }

        function removeTypingIndicator() { const indicator = document.getElementById('typingIndicator'); if (indicator) indicator.remove(); }
        function showChatError(msg) { chatErrorText.textContent = msg; chatError.style.display = 'flex'; }
        function hideChatError() { chatError.style.display = 'none'; }

        async function sendMessage(message) {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message })
            });
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Failed to get response');
            }
            const data = await response.json();
            return data.response;
        }

        async function handleSubmit(e) {
            e.preventDefault();
            const userMessage = messageInput.value.trim();
            if (!userMessage || isLoading) return;

            messageInput.value = '';
            hideChatError();
            isLoading = true;
            sendBtn.disabled = true;

            const newUserMessage = { id: Date.now(), text: userMessage, sender: 'user', timestamp: formatTimestamp() };
            messages.push(newUserMessage);
            saveMessages();
            renderMessages();
            showTypingIndicator();

            try {
                const aiResponse = await sendMessage(userMessage);
                removeTypingIndicator();
                const newAiMessage = { id: Date.now() + 1, text: aiResponse, sender: 'ai', timestamp: formatTimestamp() };
                messages.push(newAiMessage);
                saveMessages();
                renderMessages();
            } catch (err) {
                removeTypingIndicator();
                showChatError('Failed to connect to the chatbot. Please refresh the page.');
            } finally {
                isLoading = false;
                sendBtn.disabled = false;
                messageInput.focus();
            }
        }

        function clearChat() {
            messages = [];
            localStorage.removeItem('chatHistory');
            hideChatError();
            fetch('/reset', { method: 'POST', headers: { 'Content-Type': 'application/json' } }).catch(console.error);
            renderMessages();
        }

        chatForm.addEventListener('submit', handleSubmit);
        messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); handleSubmit(e); }
        });

        renderMessages();

        // Resume Analyzer functionality
        function loadSample() {
            const sample = `RAHUL SHARMA
Email: rahul.sharma@email.com | Phone: +91-9876543210 | Location: Bangalore, India

PROFESSIONAL SUMMARY
Motivated computer science graduate with knowledge of programming languages and web development. Seeking a challenging position.

EDUCATION
Bachelor of Technology in Computer Science | XYZ Institute of Technology, Bangalore | 2020-2024 | CGPA: 7.8/10

TECHNICAL SKILLS
- Programming: Java, Python, C++
- Web: HTML, CSS, JavaScript
- Database: MySQL
- Tools: Git, VS Code

PROJECTS
1. Library Management System (Academic) - Java, MySQL
2. E-commerce Website (Personal) - HTML, CSS, JavaScript

INTERNSHIP
Web Development Intern | ABC Tech Solutions | June 2023 - July 2023
- Worked on company website redesign
- Fixed bugs and added new features

CERTIFICATIONS
- Python for Everybody - Coursera (2022)
- Web Development Bootcamp - Udemy (2023)`;
            document.getElementById('resumeInput').value = sample;
        }

        async function analyzeResume() {
            const resumeText = document.getElementById('resumeInput').value.trim();
            const analyzeBtn = document.getElementById('analyzeBtn');
            const errorDiv = document.getElementById('resumeError');
            const resultsDiv = document.getElementById('analysisResults');

            analyzeBtn.disabled = true;
            analyzeBtn.innerHTML = '<span class="animate-pulse">Analyzing...</span>';
            errorDiv.style.display = 'none';

            try {
                const response = await fetch('/analyze-resume', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ resume_text: resumeText || null })
                });

                if (!response.ok) throw new Error('Analysis failed');
                const data = await response.json();
                displayAnalysis(data.analysis);
            } catch (err) {
                errorDiv.textContent = 'Error: ' + err.message;
                errorDiv.style.display = 'block';
            } finally {
                analyzeBtn.disabled = false;
                analyzeBtn.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline></svg><span>Analyze Resume</span>';
            }
        }

        function displayAnalysis(analysis) {
            const scores = analysis.scores;
            const resultsDiv = document.getElementById('analysisResults');
            
            resultsDiv.innerHTML = `
                <div class="space-y-4">
                    <!-- Scores -->
                    <div class="grid grid-cols-3 gap-3 mb-4">
                        <div class="bg-gradient-to-br from-blue-50 to-blue-100 p-3 rounded-xl text-center">
                            <div class="text-2xl font-bold text-blue-600">${scores.ats_score}/100</div>
                            <div class="text-xs text-gray-600">ATS Score</div>
                        </div>
                        <div class="bg-gradient-to-br from-purple-50 to-purple-100 p-3 rounded-xl text-center">
                            <div class="text-2xl font-bold text-purple-600">${scores.quality_score}/100</div>
                            <div class="text-xs text-gray-600">Quality</div>
                        </div>
                        <div class="bg-gradient-to-br from-pink-50 to-pink-100 p-3 rounded-xl text-center">
                            <div class="text-sm font-bold text-pink-600">${scores.readiness}</div>
                            <div class="text-xs text-gray-600">Readiness</div>
                        </div>
                    </div>

                    <!-- Summary -->
                    <div class="bg-gray-50 p-3 rounded-xl">
                        <h3 class="font-bold text-gray-800 mb-2">👤 Candidate Summary</h3>
                        <p class="text-sm text-gray-600">${analysis.summary}</p>
                    </div>

                    <!-- Strengths -->
                    <div class="bg-green-50 p-3 rounded-xl">
                        <h3 class="font-bold text-green-800 mb-2">💪 Strengths</h3>
                        <ul class="text-sm text-gray-700 space-y-1">
                            ${analysis.strengths.slice(0, 4).map(s => `<li>• <b>${s.strength}:</b> ${s.details}</li>`).join('')}
                        </ul>
                    </div>

                    <!-- Weaknesses -->
                    <div class="bg-red-50 p-3 rounded-xl">
                        <h3 class="font-bold text-red-800 mb-2">⚠️ Areas to Improve</h3>
                        <ul class="text-sm text-gray-700 space-y-1">
                            ${analysis.weaknesses.slice(0, 4).map(w => `<li>• <b>${w.category}:</b> ${w.issue}</li>`).join('')}
                        </ul>
                    </div>

                    <!-- ATS Suggestions -->
                    <div class="bg-blue-50 p-3 rounded-xl">
                        <h3 class="font-bold text-blue-800 mb-2">📈 ATS Tips</h3>
                        <ul class="text-sm text-gray-700 space-y-1">
                            ${analysis.ats_suggestions.slice(0, 5).map(s => `<li>• ${s}</li>`).join('')}
                        </ul>
                    </div>

                    <!-- Recommended Projects -->
                    <div class="bg-purple-50 p-3 rounded-xl">
                        <h3 class="font-bold text-purple-800 mb-2">🚀 Recommended Projects</h3>
                        <ul class="text-sm text-gray-700 space-y-1">
                            ${analysis.recommended_projects.slice(0, 3).map(p => `<li>• <b>${p.project}</b> (${p.tech_stack})</li>`).join('')}
                        </ul>
                    </div>

                    <!-- Final Verdict -->
                    <div class="bg-gradient-to-r from-gray-50 to-gray-100 p-4 rounded-xl border-2 border-gray-200">
                        <h3 class="font-bold text-gray-800 mb-2">📝 Final Verdict</h3>
                        <p class="text-sm text-gray-700 whitespace-pre-line">${analysis.final_verdict}</p>
                    </div>
                </div>
            `;
        }

        function exportReport() {
            alert('Export feature coming soon!');
        }

        // Initialize
        renderMessages();
    </script>
</body>
</html>
"""
    return HTMLResponse(content=html_content)


@app.get("/health")
async def health_check():
    """Check if the AI model is loaded and ready."""
    chatbot = get_chatbot()
    return {
        "model_loaded": chatbot.initialized,
        "model_name": chatbot.model_name if chatbot.initialized else None,
        "status": "ready" if chatbot.initialized else "loading"
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Send a message to the AI chatbot and get a response."""
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    try:
        chatbot = get_chatbot()
        response = chatbot.get_response(request.message.strip())
        return ChatResponse(response=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")


@app.post("/reset", response_model=dict)
async def reset_chat():
    """Reset the chat history and start a new conversation."""
    try:
        chatbot = get_chatbot()
        chatbot.reset()
        return {"status": "success", "message": "Chat history cleared"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error resetting chat: {str(e)}")


@app.post("/analyze-resume", response_model=dict)
async def analyze_resume(request: ResumeAnalysisRequest):
    """Analyze a resume and generate a comprehensive ATS report."""
    try:
        analyzer = get_analyzer()
        analysis = analyzer.analyze_resume(request.resume_text)
        return {"status": "success", "analysis": analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing resume: {str(e)}")


if __name__ == "__main__":
    print("=" * 50)
    print("  AI Chatbot + Resume Analyzer")
    print("=" * 50)
    print("\n  Starting server...")
    print("  Open http://localhost:8000 in your browser\n")
    print("  Features:")
    print("    - AI Chat: Natural conversations")
    print("    - Resume Analyzer: ATS compatibility reports")
    print("=" * 50 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)

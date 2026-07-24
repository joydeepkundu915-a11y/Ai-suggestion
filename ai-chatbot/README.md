# AI Chatbot

A web-based AI chatbot application powered by Hugging Face's DialoGPT model. Runs 100% locally - no API keys required!

## Features

- 🤖 **AI-Powered Conversations** - Natural, context-aware responses using DialoGPT-medium model
- 💬 **Real-time Chat Interface** - Modern, responsive UI with TailwindCSS
- 💾 **Chat History** - Conversations persist in browser localStorage
- ⚡ **Single Server** - FastAPI serves both backend and frontend
- 🎨 **Beautiful UI** - Smooth animations and gradients
- 🔒 **Privacy First** - All processing happens locally on your machine
- 🚀 **No Node.js Required** - Pure Python setup!

## Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | HTML + JavaScript + TailwindCSS (CDN) |
| Backend | Python FastAPI |
| AI Model | Hugging Face DialoGPT-medium |

## Prerequisites

- **Python 3.9+**
- **4GB+ RAM** recommended (AI model requires ~2GB)
- **Internet connection** (for initial model download)

## Quick Start

### 1. Navigate to Project

```cmd
cd ai-chatbot
```

### 2. Setup (First Time Only)

```cmd
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run the Chatbot

```cmd
cd backend
venv\Scripts\activate
python main.py
```

Then open **http://localhost:8000** in your browser!

**Note:** On first run, the DialoGPT-medium model (~1.5GB) will download automatically. This may take a few minutes.

## Usage

1. Open your browser and navigate to `http://localhost:8000`
2. Type a message in the input field
3. Press Enter or click Send
4. Wait for the AI to respond (may take a few seconds)
5. Continue the conversation!

### Tips for Better Conversations

- Be specific and clear in your messages
- The AI maintains context from previous messages
- Ask questions for more engaging responses
- Type naturally - the model understands casual language

### Tips for Better Conversations

- Be specific and clear in your messages
- The AI maintains context from previous messages
- Ask questions for more engaging responses
- Type naturally - the model understands casual language

## Project Structure

```
ai-chatbot/
├── backend/
│   ├── main.py           # FastAPI server
│   ├── chatbot.py        # AI model wrapper
│   └── requirements.txt  # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx       # Main chat component
│   │   └── main.jsx      # React entry point
│   ├── index.html
│   ├── package.json
│   ├── tailwind.config.js
│   └── vite.config.js
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/health` | Check model status |
| POST | `/chat` | Send message, get response |
| POST | `/reset` | Clear chat history |

## Troubleshooting

### Backend Issues

**Model not loading:**
- Ensure you have enough RAM (at least 4GB free)
- Check internet connection for initial download
- Verify Python version is 3.9+

**Port 8000 already in use:**
```bash
# Change port in main.py:
uvicorn.run(app, host="0.0.0.0", port=8001)
```

### Frontend Issues

**Cannot connect to backend:**
- Ensure backend is running on port 8000
- Check CORS settings if using different ports
- Verify no firewall blocking localhost connections

**Dependencies not installing:**
```bash
# Clear npm cache
npm cache clean --force
npm install
```

## Customization

### Change AI Model

Edit `backend/chatbot.py`:

```python
# Available models:
self.model_name = "microsoft/DialoGPT-small"    # Faster, less accurate
self.model_name = "microsoft/DialoGPT-medium"   # Balanced (default)
self.model_name = "microsoft/DialoGPT-large"    # More accurate, slower
```

### Change UI Colors

Edit `frontend/tailwind.config.js` to customize the color scheme.

### Change Chat Interface

Edit `frontend/src/App.jsx` to modify the UI components.

## Performance Notes

- First message may take 10-30 seconds (model initialization)
- Subsequent responses typically take 1-5 seconds
- Larger models = better responses but slower performance
- Chat history is limited to last 1000 tokens for memory efficiency

## License

MIT License - Feel free to use and modify!

## Credits

- **Model:** [Microsoft DialoGPT](https://huggingface.co/microsoft/DialoGPT-medium)
- **Frontend:** React + Vite + TailwindCSS
- **Backend:** FastAPI + Hugging Face Transformers

---

Built with ❤️ for learning and experimentation

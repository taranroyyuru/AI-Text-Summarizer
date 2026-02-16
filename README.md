# Text Summarizer

A simple AI-powered text summarization app using LLaMA 3.1 via Groq API, FastAPI, and Streamlit.

## Tech Stack

- **Groq API** - Cloud-hosted LLaMA 3.1 model
- **FastAPI** - Backend API
- **Streamlit** - Frontend UI

## Setup

1. Clone the repo and create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install fastapi uvicorn streamlit requests python-multipart
```

3. Set your Groq API key (get one free at https://console.groq.com):
```bash
export GROQ_API_KEY="your-api-key-here"
```

## Run

Start the backend (Terminal 1):
```bash
export GROQ_API_KEY="your-api-key-here"
uvicorn backend.main:app --reload
```

Start the frontend (Terminal 2):
```bash
streamlit run frontend/app.py
```

Open http://localhost:8501 in your browser.

## Usage

1. Paste text into the text area
2. Click "Summarize"
3. View the AI-generated summary

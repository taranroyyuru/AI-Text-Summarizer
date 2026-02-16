from fastapi import FastAPI, Form
import requests
import os

app = FastAPI()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "your-api-key-here")

@app.post("/summarize/")
def summarize(text: str = Form(...)):
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "user", "content": f"Summarize this:\n\n{text}"}
            ]
        },
        timeout=60
    )
    result = response.json()

    if "error" in result:
        return {"summary": f"Error: {result['error']['message']}"}

    return {"summary": result["choices"][0]["message"]["content"]}

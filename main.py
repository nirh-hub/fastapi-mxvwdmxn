
import os
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from pydantic import BaseModel

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Nithiii AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"status": "Nithiii AI backend is running"}


@app.post("/chat")
def chat(request: ChatRequest):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        logging.error("GEMINI_API_KEY is missing")
        return {"reply": "Gemini API key is not configured."}

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=request.message
        )

        if not response.text:
            logging.error("Gemini returned an empty response")
            return {"reply": "Gemini returned an empty response."}

        return {"reply": response.text}

    except Exception:
        logging.exception("Gemini connection failed")
        return {
            "reply": "Gemini connection failed. Please check server logs."
        }

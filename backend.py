from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import google.generativeai as genai
import os

app = FastAPI()

# Allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure Gemini
genai.configure(api_key=os.getenv("AIzaSyA-xAa2spCpxMhEc4VmRYb6agCXGVESAts"))

@app.post("/generate")
async def generate_post(data: Request):
    body = await data.json()
    tone = body.get("tone", "Professional")
    user_input = body.get("user_input", "")
    hashtags = body.get("hashtags", "")

    prompt = f"""
    You're a professional LinkedIn post writer.

    Turn the following notes into a clean, engaging LinkedIn post.
    Tone: {tone}

    Notes:
    {user_input}

    Include relevant hashtags if provided: {hashtags}
    Avoid excessive emojis or buzzwords.
    """

    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)

    return {"post": response.text}

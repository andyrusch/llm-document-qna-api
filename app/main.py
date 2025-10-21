# app/main.py

from fastapi import FastAPI
from app.routes import qna

app = FastAPI(
    title="LLM Document Q&A API",
    version="1.0.0",
    description="Upload documents and ask questions using OpenAI + LangChain."
)

# Include Q&A routes
app.include_router(qna.router)

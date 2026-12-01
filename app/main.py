
from fastapi import FastAPI

from app.routes.upload import router as upload_router
from app.routes.chat import router as chat_router

app = FastAPI(
    title="Document AI Chatbot",
    description="RAG Based Document Chatbot using Ollama",
    version="1.0.0"
)

# Register Upload Router
app.include_router(
    upload_router,
    tags=["Document Upload"]
)

# Register Chat Router
app.include_router(
    chat_router,
    tags=["Document Chat"]
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Document AI Chatbot",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

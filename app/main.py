from fastapi import FastAPI
from app.routes.upload import router as upload_router
from app.routes.chat import router as chat_router

# Create the FastAPI application.
app = FastAPI(
    title="Document AI Chatbot",
    description="RAG Based Document Chatbot using Ollama",
    version="1.0.0"
)

# Register the upload and chat endpoints.
app.include_router(upload_router, tags=["Document Upload"])
app.include_router(chat_router, tags=["Document Chat"])

@app.get("/")
def home():
    # Return a simple welcome response.
    return {"message": "Welcome to Document AI Chatbot", "status": "running"}

@app.get("/health")
def health():
    # Return a basic service health response.
    return {"status": "healthy"}

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment values from the .env file.
load_dotenv()

# Resolve the project root from this configuration file.
BASE_DIR = Path(__file__).resolve().parent.parent

# Store uploaded documents outside the source folders.
UPLOAD_DIR = BASE_DIR / os.getenv("UPLOAD_DIR","uploads")

# Store each document's FAISS database in this directory.
VECTOR_DB_DIR = BASE_DIR / os.getenv("VECTOR_DB_DIR","vector_db")

# Configure the Ollama server address and response model.
OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2"
)

# Create the upload and vector folders at application startup.
UPLOAD_DIR.mkdir(parents=True,exist_ok=True)
VECTOR_DB_DIR.mkdir(parents=True,exist_ok=True)

# Set the maximum upload size to 30 MB.
MAX_FILE_SIZE = 30 * 1024 * 1024

# List all document extensions accepted by the API.
ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt"
}

# Configure the Hugging Face model used for text embeddings.
EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)
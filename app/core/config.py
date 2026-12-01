import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables

load_dotenv()

# Project root directory 

BASE_DIR = Path(__file__).resolve().parents[2]

# Upload directory 

UPLOAD_DIR = BASE_DIR / os.getenv("UPLOAD_DIR","uploads")

# Vector database directory 

VECTOR_DB_DIR = BASE_DIR / os.getenv("VECTOR_DB_DIR","vector_db")

# Ollama configration 

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2"
)

# Create directory if they don,t exist 

UPLOAD_DIR.mkdir(parents=True,exist_ok=True)
VECTOR_DB_DIR.mkdir(parents=True,exist_ok=True)

# Upload configration 

MAX_FILE_SIZE = 10*1024*1024 # 10 mb

ALLOWED_EXTENTIONS = {
    ".pdf",
    ".docx",
    ".txt"
}

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
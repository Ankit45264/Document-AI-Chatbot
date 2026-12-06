
# Document AI Chatbot

A simple RAG-based chatbot that answers questions from uploaded PDF, DOCX, and TXT documents.

## Features

- Upload PDF, DOCX, or TXT files (maximum 30 MB)
- Split documents into overlapping text chunks
- Create embeddings with Hugging Face
- Search relevant content using FAISS
- Generate answers with a local Ollama model
- Use a Streamlit chat interface
- Store uploaded files and vector databases locally

## Tech Stack

- **Frontend:** Streamlit
- **Backend:** FastAPI
- **RAG Framework:** LangChain
- **LLM:** Ollama
- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2`
- **Vector Store:** FAISS

## Project Structure

```text
app/
  core/config.py       # Environment and application settings
  routes/              # Upload and chat API endpoints
  services/            # Document loading, chunking, embeddings, RAG
app_ui.py              # Streamlit interface
requirements.txt       # Python dependencies
.env                   # Local configuration
```

## Setup

### 1. Create a virtual environment

```bash
python -m venv myenv
myenv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install and start Ollama

Install Ollama, then download the configured model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running at `http://localhost:11434`.

### 4. Configure environment variables

Create or update `.env` in the project root:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
UPLOAD_DIR=uploads
VECTOR_DB_DIR=vector_db
```

## Run the Application

Start the FastAPI backend:

```bash
uvicorn app.main:app --reload
```

Open another terminal and start Streamlit:

```bash
myenv\Scripts\activate
streamlit run app_ui.py
```

- Streamlit UI: <http://localhost:8501>
- FastAPI API: <http://localhost:8000>
- API documentation: <http://localhost:8000/docs>

## How to Use

1. Open the Streamlit interface.
2. Upload a PDF, DOCX, or TXT document.
3. Wait for document processing to finish.
4. Ask a question in the chat box.
5. The chatbot returns an answer from the uploaded document.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Check application status |
| `GET` | `/health` | Check backend health |
| `POST` | `/upload` | Upload and index a document |
| `POST` | `/chat` | Ask a question about a document |

## Notes

- Answers are based only on the uploaded document context.
- If the answer is not present in the document, the chatbot will clearly state this.
- Uploaded documents are stored in `uploads/`.
- FAISS indexes are stored separately in `vector_db/`.
=======
# Document-AI-Chatbot


from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from langchain_ollama import OllamaLLM

from app.services.vector_store import load_vector_store
from app.core.config import OLLAMA_MODEL

router = APIRouter()

llm = OllamaLLM(
    model=OLLAMA_MODEL
)


class ChatRequest(BaseModel):
    document_id: str
    question: str


@router.post("/chat")
async def chat(request: ChatRequest):

    try:
        document_id = request.document_id
        question = request.question.strip()

        if not question:
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )

        # Load FAISS database
        try:
            vector_store = load_vector_store(document_id)
        except FileExistsError:
            raise HTTPException(
                status_code=404,
                detail="Document vector database not found. Please upload again."
            )

        # Retrieve relevant chunks
        docs = vector_store.similarity_search(
            question,
            k=4
        )

        if not docs:
            raise HTTPException(
                status_code=404,
                detail="No relevant content found"
            )

        # Prepare context
        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        # Prepare prompt
        prompt = f"""
You are a helpful Document AI Assistant.

Answer the question using only the given context.

If the answer is not available in the context,
clearly say that it is not available.

Context:
{context}

Question:
{question}

Answer:
"""

        # Generate answer
        answer = llm.invoke(prompt)

        return {
            "success": True,
            "document_id": document_id,
            "answer": answer
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

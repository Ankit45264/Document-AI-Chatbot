
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.rag_chain import create_rag_chain

router = APIRouter()

# Request model used to validate chat API input.
class ChatRequest(BaseModel):
    document_id: str
    question: str


@router.post("/chat")
async def chat(request: ChatRequest):
    try:
        # Remove accidental whitespace and reject empty questions.
        question = request.question.strip()
        if not question:
            raise HTTPException(status_code=400, detail="Question cannot be empty")

        # Build the RAG chain and generate an answer from the selected document.
        answer = create_rag_chain(request.document_id).invoke({"question": question})

        return {
            "success": True,
            "document_id": request.document_id,
            "answer": answer,
        }
    
    except HTTPException:
        raise
    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Document vector database not found. Please upload again.",
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat request failed: {str(e)}",
        )

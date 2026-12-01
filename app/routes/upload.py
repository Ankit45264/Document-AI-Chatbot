
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from uuid import uuid4

from app.core.config import (
    UPLOAD_DIR,
    MAX_FILE_SIZE,
    ALLOWED_EXTENTIONS
)

from app.services.document_loader import load_document
from app.services.text_splitter import split_documents
from app.services.vector_store import create_vector_store

router = APIRouter()


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENTIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are allowed"
        )

    document_id = str(uuid4())

    safe_filename = f"{document_id}{extension}"
    file_path = UPLOAD_DIR / safe_filename

    file_size = 0

    try:
        # 1. Save uploaded file
        with open(file_path, "wb") as buffer:

            while True:
                chunk = await file.read(1024 * 1024)

                if not chunk:
                    break

                file_size += len(chunk)

                if file_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="File size cannot exceed 10 MB"
                    )

                buffer.write(chunk)

        if file_size == 0:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        # 2. Load document
        documents = load_document(str(file_path))

        # 3. Split document into chunks
        chunks = split_documents(documents)

        # 4. Create and save FAISS Vector Store
        vector_store = create_vector_store(
            chunks,
            document_id
        )

        # 5. Return success response
        return {
            "success": True,
            "message": "Document uploaded and processed successfully",
            "document_id": document_id,
            "filename": file.filename,
            "file_type": extension,
            "file_size": file_size,
            "total_chunks": len(chunks)
        }

    except HTTPException:
        file_path.unlink(missing_ok=True)
        raise

    except Exception as e:
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(e)}"
        )

    finally:
        await file.close()


from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from uuid import uuid4

from app.core.config import (
    ALLOWED_EXTENSIONS,
    MAX_FILE_SIZE,
    UPLOAD_DIR,
)

from app.services.document_loader import load_document
from app.services.text_splitter import split_documents
from app.services.vector_store import create_vector_store

router = APIRouter()

# Read uploaded files one megabyte at a time to avoid loading them fully in memory.
CHUNK_SIZE = 1024 * 1024


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    # Reject requests that do not include a filename.
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    extension = Path(file.filename).suffix.lower()

    # Allow only document formats supported by the loader.
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are allowed"
        )

    document_id = str(uuid4())

    # Store the upload with a unique name so documents do not overwrite each other.
    safe_filename = f"{document_id}{extension}"
    file_path = UPLOAD_DIR / safe_filename

    file_size = 0
    try:
        # Stream the upload to disk while checking the total file size.
        with open(file_path, "wb") as buffer:
            while True:
                chunk = await file.read(CHUNK_SIZE)
                if not chunk:
                    break
                file_size += len(chunk)
                if file_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="File size cannot exceed 30 MB"
                    )
                buffer.write(chunk)

        if file_size == 0:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        # Load, split, embed, and index the document.
        documents = load_document(str(file_path))
        chunks = split_documents(documents)
        create_vector_store(chunks, document_id)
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
        # Remove partial or rejected uploads before returning the HTTP error.
        file_path.unlink(missing_ok=True)
        raise

    except Exception as e:
        # Remove the upload if document processing fails.
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(e)}"
        )

    finally:
        await file.close()

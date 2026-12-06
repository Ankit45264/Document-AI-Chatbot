from pathlib import Path
from langchain_community.vectorstores import FAISS
from app.core.config import VECTOR_DB_DIR
from app.services.embedding import get_embedding_model

def create_vector_store(chunks, document_id: str):
    if not chunks:
        raise ValueError("No document chunks provided")

    # Create embeddings for the document chunks.
    embedding = get_embedding_model()

    # Build the FAISS vector store from the document chunks.
    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embedding
    )

    # Save the vector store in a folder named with the document ID.
    save_path = Path(VECTOR_DB_DIR) / document_id
    save_path.mkdir(parents=True, exist_ok=True)
    vector_store.save_local(str(save_path))

    return vector_store


def load_vector_store(document_id: str):
    load_path = Path(VECTOR_DB_DIR) / document_id
    if not load_path.exists():
        raise FileNotFoundError("Vector database not found")

    # Load the same embedding model used when the vector store was created.
    embeddings = get_embedding_model()

    # Load the saved FAISS database for the document.
    return FAISS.load_local(
        str(load_path),
        embeddings,
        allow_dangerous_deserialization=True
    )
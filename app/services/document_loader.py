from pathlib import Path

from langchain_community.document_loaders import (
    Docx2txtLoader,
    PyPDFLoader,
    TextLoader,
)

def load_document(file_path: str):
    # Convert the file path into a Path object for validation.
    file_path = Path(file_path)

    # Stop loading when the uploaded file does not exist.
    if not file_path.exists():
        raise FileNotFoundError(f"Document not found: {file_path}")

    loaders = {
        ".pdf": lambda: PyPDFLoader(str(file_path)),
        ".docx": lambda: Docx2txtLoader(str(file_path)),
        ".txt": lambda: TextLoader(str(file_path), encoding="utf-8"),
    }
    # Select the loader that matches the file extension.
    loader_factory = loaders.get(file_path.suffix.lower())
    if loader_factory is None:
        raise ValueError("Only PDF, DOCX and TXT files are supported")

    # Load the document contents into LangChain Document objects.
    documents = loader_factory().load()
    if not documents:
        raise ValueError("No content found in document")

    return documents
from pathlib import Path

from langchain_community.document_loaders import Docx2txtLoader,PyPDFLoader,TextLoader


def load_document(file_path: str):
    # Convert the file path into a Path object for validation.
    file_path = Path(file_path)

    # Stop loading when the uploaded file does not exist.
    if not file_path.exists():
        raise FileNotFoundError(f"Document not found: {file_path}")

    extension = file_path.suffix.lower()

    try:
        if extension == ".pdf":
            loader = PyPDFLoader(str(file_path))
        elif extension == ".docx":
            loader = Docx2txtLoader(str(file_path))
        elif extension == ".txt":
            loader = TextLoader(str(file_path), encoding="utf-8")
        else:
            raise ValueError("Only PDF, DOCX and TXT files are supported")
        
    except Exception as e:
        raise ValueError(f"Failed to load document: {e}")   



    if loader is None:
        raise ValueError("Only PDF, DOCX and TXT files are supported")

    # Load the document contents into LangChain Document objects.
    documents = loader().load()
    if not documents:
        raise ValueError("No content found in document")

    return documents
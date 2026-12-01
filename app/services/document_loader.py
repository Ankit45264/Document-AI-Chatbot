from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader,Docx2txtLoader,TextLoader

def load_document(file_path:str):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileExistsError(
            f"Document not found: {file_path}"
        )

    extention = file_path.suffix.lower()

    if extention == ".pdf":
        loader = PyPDFLoader(str(file_path))

    elif extention == ".docx":
        loader = Docx2txtLoader(str(file_path))
    
    elif extention == ".txt":
        loader = TextLoader(str(file_path),encoding="utf-8")

    else:
        raise ValueError(
            "Only pdf, docx and txt file are supported"
        )

    documents = loader.load()

    if not documents:
        raise ValueError(
            "No content found in document"
        )

    return documents
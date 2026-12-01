from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    """
    Split the loaded documents into smaller chunks
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )

    chunks = text_splitter.split_documents(documents)

    if not chunks:
        raise ValueError(
            "No text chunks generated"
        )

    return chunks
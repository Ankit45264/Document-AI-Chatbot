from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    # Split text into 1000-character chunks with overlapping context.
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )

    # Split every loaded document into reusable text chunks.
    chunks = text_splitter.split_documents(documents)
    if not chunks:
        raise ValueError("No text chunks generated")
    return chunks
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough

from app.core.config import OLLAMA_BASE_URL, OLLAMA_MODEL
from app.services.vector_store import load_vector_store

# Initialize the Ollama model once and reuse it for chat requests.
llm = ChatOllama(
    model=OLLAMA_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0.2,
)

# Convert the RAG chain output into plain text.
parser = StrOutputParser()

def format_docs(documents):
    # Combine retrieved document chunks into one context block.
    return "\n\n".join(document.page_content for document in documents)

def create_rag_chain(document_id: str):
    # Load the FAISS database belonging to this document.
    vector_store = load_vector_store(document_id)

    # Retrieve the four most relevant document chunks.
    retriever = vector_store.as_retriever(
        search_kwargs={"k": 4}
    )

    # Restrict the model to answer using only retrieved document context.
    prompt = ChatPromptTemplate.from_template(
        """
        You are a helpful Document AI Assistant.

        Answer the user's question using ONLY the provided document context.

        If the answer is not available in the context, clearly say:
        "The answer is not available in the document."

        Document Context:
        {context}        

        User Question:
        {question}

        Answer:

"""
    )
    # Build and return the retrieval, prompt, model, and parser chain.
    return (
        RunnablePassthrough.assign(
            context=(
                RunnableLambda(lambda inputs: retriever.invoke(inputs["question"]))
                | format_docs
            )
        )
        | prompt | llm | parser
    )
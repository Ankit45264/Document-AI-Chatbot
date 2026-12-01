from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from app.core.config import OLLAMA_BASE_URL,OLLAMA_MODEL
from app.services.vector_store import load_vector_store

# Initialize ollama LLM

llm = ChatOllama(
    model=OLLAMA_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0
)

# create parser object 
parser = StrOutputParser()

# Format retrieved documents 

def format_docs(documents):
    return "\n\n".join(document.page_content for document in documents)

# Create RAG chain

def create_rag_chain(document_id:str):

    # Load FAISS vector database 
    vector_store = load_vector_store(document_id)

    # Create retriever 

    retriever = vector_store.as_retriever(
        search_kwargs = {
            "k":4
        }
    )


    # Create Prompt template 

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

    # Build RAG Chain
    rag_chain = (
        RunnablePassthrough.assign(
            context = retriever | format_docs
        )
        | prompt | llm | parser

    )

    return rag_chain
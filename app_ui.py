import streamlit as st 
import requests

# Backend API URL

API_URL = "http://localhost:8000"

# Page configration 

st.set_page_config(
    page_title="Document AI Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Custom CSS 

st.markdown("""
<style>
.stApp {
    background-color: #0f172a;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.main-title {
    font-size: 32px;
    font-weight: 700;
    color: #8b9cff;
}

.subtitle {
    color: #9ca3af;
    font-size: 15px;
}

.stButton button {
    background-color: #6366f1;
    color: white;
    border-radius: 10px;
    border: none;
    width: 100%;
}

.stButton button:hover {
    background-color: #4f46e5;
    color: white;
}

[data-testid="stChatMessage"] {
    background-color: #1e293b;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Session State 

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None

if "message" not in st.session_state:
    st.session_state.message = []

# Sidebar 

with st.sidebar:
    st.markdown("## 🤖 Document AI")

    st.caption("Your Intelligent Document Assistant")

    st.divider()

    st.markdown("### 📁 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose your document",
        type=["pdf", "docx", "txt"]
    )

    if st.button("Upload Document"):
        if uploaded_file is None:
            st.warning("Please select a document first.")
        else:
            try:
                with st.spinner("Uploading document..."):
                    response = requests.post(
                        f"{API_URL}/upload",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                uploaded_file.type
                            )
                        },
                        timeout=60
                    )
                    response.raise_for_status()
                    result = response.json()
                    st.session_state.document_id = result["document_id"]
                    st.session_state.document_name = uploaded_file.name
                    st.session_state.message = []
                st.success("Document uploaded successfully!")
            except requests.RequestException as e:
                st.error(f"Upload failed: {e}")

    st.divider()

    if st.session_state.document_name:
        st.markdown("### 📄 Current Document")
        st.success(st.session_state.document_name)

    if st.button("🗑️ Clear Chat"):
        st.session_state.message = []
        st.rerun()

    st.divider()
    st.caption("Powered by LangChain + Ollama + FAISS")

# Main Dashboard 

st.markdown(
    '<div class="main-title">Document AI Chatbot 🤖</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload documents and ask questions using AI.</div>',
    unsafe_allow_html=True
)

st.divider()


# Welcome section 

if not st.session_state.message:

    st.markdown("### 👋 Welcome!")

    st.write(
        "I can help you understand your documents. "
        "Upload a PDF, DOCX or TXT file and start asking questions."
    )

    col1,col2,col3 = st.columns(3)

    with col1:
         st.info("📄 **Document Upload**\n\nUpload your files easily.")

    with col2:
        st.info("🔍 **Smart Search**\n\nFind relevant information.")

    with col3:
        st.info("💬 **AI Answers**\n\nGet answers from your documents.")

# Display chat History 

for message in st.session_state.message:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input 

question = st.chat_input("Ask something about your document...")

if question:

    if not st.session_state.document_id:
        st.warning("Please upload a document first.")

    else:
        st.session_state.message.append({
            "role":"user",
            "content":question

        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("AI is thinking..."):

                try:
                    response = requests.post(
                        f"{API_URL}/chat",
                        json={
                            "document_id":st.session_state.document_id,
                            "question":question
                        },
                        timeout=60
                    )

                    response.raise_for_status()

                    result = response.json()

                    answer = result["answer"]

                    st.markdown(answer)

                    st.session_state.message.append({
                        "role":"assistant",
                        "content":answer
                    })

                except requests.ReadTimeout as e:
                    st.error(f"Chat API error: {e}")

                except requests.RequestException as e:
                    st.error(f"Chat API error: {e}")

                except (KeyError, ValueError):
                    st.error("Invalid response received from server.")
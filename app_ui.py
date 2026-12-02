import streamlit as st
import requests

# Backend API URL
API_URL = "http://localhost:8000"

# Configure the page title, icon, layout, and sidebar.
st.set_page_config(
    page_title="Document AI Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply the custom dark theme and chat styles.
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

# Preserve document and chat state between Streamlit reruns.
st.session_state.setdefault("document_id", None)
st.session_state.setdefault("document_name", None)
st.session_state.setdefault("message", [])

# Render upload and document controls in the sidebar.
with st.sidebar:
    st.markdown("## 🤖 Document AI")

    st.caption("Your Intelligent Document Assistant")

    st.divider()

    st.markdown("### 📁 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose your document",
        type=["pdf", "docx", "txt"]
    )

    # Upload the selected file to the FastAPI server.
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
                        timeout=120
                    )
                    response.raise_for_status()
                    result = response.json()

                    # Remember the uploaded document for later chat requests.
                    st.session_state.document_id = result["document_id"]
                    st.session_state.document_name = uploaded_file.name
                    st.session_state.message = []
                st.success("Document uploaded successfully!")
            except requests.RequestException as e:
                st.error(f"Upload failed: {e}")

    st.divider()

    # Show the name of the currently selected document.
    if st.session_state.document_name:
        st.markdown("### 📄 Current Document")
        st.success(st.session_state.document_name)

    # Clear chat messages without removing the uploaded document.
    if st.button("🗑️ Clear Chat"):
        st.session_state.message = []
        st.rerun()

    st.divider()
    st.caption("Powered by LangChain + Ollama + FAISS")

# Render the main page title and description.
st.markdown(
    '<div class="main-title">Document AI Chatbot 🤖</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload documents and ask questions using AI.</div>',
    unsafe_allow_html=True
)

st.divider()

# Show a welcome guide before the chat contains messages.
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

# Render all previous chat messages.
for message in st.session_state.message:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Display the chat input and wait for a question.
question = st.chat_input("Ask something about your document...")

if question:

    if not st.session_state.document_id:
        st.warning("Please upload a document first.")

    else:
        # Add the user's question to the visible chat history.
        st.session_state.message.append({
            "role":"user",
            "content":question

        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("AI is thinking..."):
                try:
                    # Send the document ID and question to the chat endpoint.
                    response = requests.post(
                        f"{API_URL}/chat",
                        json={
                            "document_id":st.session_state.document_id,
                            "question":question
                        },
                        timeout=180
                    )

                    response.raise_for_status()

                    result = response.json()

                    answer = result["answer"]

                    st.markdown(answer)

                    # Save the generated answer in chat history.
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
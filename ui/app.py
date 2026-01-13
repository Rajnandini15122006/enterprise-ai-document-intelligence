import streamlit as st
import requests
import time

BACKEND_URL = "http://127.0.0.1:8000"

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Enterprise AI Document Intelligence",
    page_icon="",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton button {
        background-color: #0d6efd;
        color: white;
        border-radius: 8px;
        height: 45px;
    }
    .stTextInput input {
        border-radius: 8px;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown("""
<h1 style="text-align:center;">Enterprise AI Document Intelligence</h1>
<p style="text-align:center; color: gray;">
Ask questions over private documents using Retrieval-Augmented Generation
</p>
""", unsafe_allow_html=True)

st.divider()

# -----------------------------
# SIDEBAR – DOCUMENT UPLOAD
# -----------------------------
with st.sidebar:
    st.header("📤 Upload & Index Document")

    uploaded_file = st.file_uploader(
        "Upload a PDF file",
        type=["pdf"]
    )

    if uploaded_file:
        if st.button("📥 Upload Document"):
            with st.spinner("Indexing document..."):
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                response = requests.post(
                    f"{BACKEND_URL}/documents/upload",
                    files=files
                )

            if response.status_code == 200:
                st.success("Document indexed successfully")
                st.json(response.json())
            else:
                st.error("Upload failed")

# -----------------------------
# MAIN CONTENT – QUESTION + ANSWER
# -----------------------------
st.header("❓ Ask the AI")

col1, col2 = st.columns([3, 1])

with col1:
    question = st.text_input(
        "Enter your question",
        placeholder="e.g. What is the project about?"
    )

with col2:
    top_k = st.selectbox(
        "Context Chunks",
        options=[1, 2, 3, 4, 5],
        index=2
    )

if st.button("🚀 Get Answer"):
    if not question.strip():
        st.warning("Please enter a question")
    else:
        progress = st.progress(0)
        status = st.empty()

        status.info("🔍 Searching document knowledge...")
        progress.progress(40)
        time.sleep(0.5)

        payload = {
            "question": question,
            "top_k": top_k
        }

        status.info("🧠 Generating answer with AI...")
        progress.progress(75)

        response = requests.post(
            f"{BACKEND_URL}/query/",
            json=payload
        )

        progress.progress(100)

        if response.status_code == 200:
            result = response.json()
            status.success("Answer ready")

            # ANSWER CARD
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("🧠 AI Answer")
            st.write(result["answer"])
            st.markdown('</div>', unsafe_allow_html=True)

            # SOURCES
            st.subheader("📚 Source References")
            for i, src in enumerate(result["sources"], start=1):
                with st.expander(f"Source {i}"):
                    st.write(src)
        else:
            status.error("Failed to get answer")

# -----------------------------
# FOOTER
# -----------------------------
st.divider()
st.caption("Built as a Major Project • Powered by RAG, FAISS & Local LLM")

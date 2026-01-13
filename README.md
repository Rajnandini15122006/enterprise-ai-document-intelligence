# 🧠 Enterprise AI Document Intelligence Platform

An end-to-end AI application that allows users to upload PDF documents and ask natural-language questions, returning accurate answers grounded strictly in the document content using Retrieval-Augmented Generation (RAG).

---

## ✨ Features

- 📄 Upload and process PDF documents
- 🔍 Semantic search using FAISS (meaning-based retrieval)
- 🧠 AI-powered question answering using a local LLM (Mistral via Ollama)
- 📚 Transparent source references for every answer
- 🎨 Professional Streamlit UI with progress indicators
- 💯 Fully free and local stack (no paid APIs)

---

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI
- **Embeddings:** Sentence-Transformers
- **Vector DB:** FAISS
- **LLM:** Mistral (via Ollama)
- **Frontend:** Streamlit

---

## ▶️ How to Run

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start backend
uvicorn app.main:app --reload

# Start UI
streamlit run ui/app.py
```

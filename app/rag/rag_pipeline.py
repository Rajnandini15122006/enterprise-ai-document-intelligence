import numpy as np
import ollama
from app.rag.embeddings import get_embedding_model
from app.rag.vector_store import load_vector_store

def semantic_search(query: str, top_k: int = 3):
    index, texts = load_vector_store()
    model = get_embedding_model()

    query_embedding = model.encode([query])
    distances, indices = index.search(
        np.array(query_embedding), top_k
    )

    results = []
    for idx in indices[0]:
        results.append(texts[idx])

    return results


def generate_answer(question: str, context_chunks: list):
    """
    Generates answer using local LLM based on retrieved chunks
    """

    context = "\n\n".join(context_chunks)

    prompt = f"""
You are an AI assistant.
Answer the question strictly using the context below.
If the answer is not present, say "Information not found in document".

Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]

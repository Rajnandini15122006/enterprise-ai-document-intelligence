import faiss
import numpy as np
from app.rag.embeddings import get_embedding_model

VECTOR_DB_PATH = "data/vector_index/faiss.index"
TEXT_STORE_PATH = "data/vector_index/texts.npy"

def create_and_save_vector_store(chunks: list):
    model = get_embedding_model()
    embeddings = model.encode(chunks)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))

    faiss.write_index(index, VECTOR_DB_PATH)
    np.save(TEXT_STORE_PATH, np.array(chunks))

def load_vector_store():
    index = faiss.read_index(VECTOR_DB_PATH)
    texts = np.load(TEXT_STORE_PATH, allow_pickle=True)
    return index, texts

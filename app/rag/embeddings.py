from sentence_transformers import SentenceTransformer

def get_embedding_model():
    """
    Loads free local embedding model
    """
    return SentenceTransformer("all-MiniLM-L6-v2")

from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.rag_pipeline import semantic_search, generate_answer

router = APIRouter()

class QueryRequest(BaseModel):
    question: str
    top_k: int = 3

@router.post("/")
def ask_question(request: QueryRequest):
    retrieved_chunks = semantic_search(
        query=request.question,
        top_k=request.top_k
    )

    answer = generate_answer(
        question=request.question,
        context_chunks=retrieved_chunks
    )

    return {
        "question": request.question,
        "answer": answer,
        "sources": retrieved_chunks
    }

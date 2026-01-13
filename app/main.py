from fastapi import FastAPI
from app.api import documents, query

app = FastAPI(
    title="Enterprise AI Decision Intelligence Platform",
    version="1.0"
)

app.include_router(documents.router, prefix="/documents")
app.include_router(query.router, prefix="/query")

@app.get("/")
def health_check():
    return {
        "status": "running",
        "message": "Enterprise AI Platform is live"
    }

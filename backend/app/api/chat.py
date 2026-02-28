from fastapi import APIRouter
from app.rag.retriever import answer_question

router = APIRouter(prefix="/chat", tags=["AI Chat"])

@router.post("/")
def chat(payload: dict):
    """
    Management AI chat (RAG-style, grounded answers)
    """
    question = payload.get("question", "")
    answer = answer_question(question)
    return {"answer": answer}
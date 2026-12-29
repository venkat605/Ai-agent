from fastapi import APIRouter
from pydantic import BaseModel

from schemas.common import success
from services.ollama_service import ask_ollama

router = APIRouter()


class AskRequest(BaseModel):
    class_level: int
    subject: str
    question: str


@router.post("/ask")
def ask(request: AskRequest):
    system = (
        f"You are a class {request.class_level} {request.subject} teacher. "
        "Answer in 2 simple lines."
    )
    answer = ask_ollama(system, request.question)
    return success({"answer": answer}, "Answer generated successfully")
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from core.database import get_connection
from schemas.common import success
from services.question_service import generate_questions

router = APIRouter()


class QuestionRequest(BaseModel):
    book_id: int
    topic: str = Field(min_length=2)
    count: int = Field(default=5, ge=1, le=10)


@router.post("/questions")
def create_questions(request: QuestionRequest, conn=Depends(get_connection)):
    questions = generate_questions(
        conn, request.book_id, request.topic, request.count
    )
    return success(questions, "Questions generated successfully")
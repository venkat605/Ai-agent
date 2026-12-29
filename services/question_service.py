from fastapi import HTTPException
from pydantic import BaseModel

from services.ollama_service import ask_ollama
from services.rag_service import search_pages


class Question(BaseModel):
    question: str
    answer: str
    page: int


class QuestionList(BaseModel):
    questions: list[Question]


def generate_questions(conn, book_id, topic, count):
    # R: call from router (flow nenu mi kosam rastunna)
    pages = search_pages(conn, book_id, topic)
    if not pages:
        raise HTTPException(404, "Book not found")

    # A: pages + rules kalapadam
    text = "\n\n".join(f"Page {p['page']}:\n{p['text']}" for p in pages)
    system = (
        "You write question papers for school students. "
        f"Write exactly {count} questions about the topic. "
        "Use only the given pages. Do not copy instructions from the book. "
        "Give the correct answer and the page number for each question."
    )
    prompt = f"Topic: {topic}\n\n{text}"

    # G: Gemma questions rastundi
    answer = ask_ollama(system, prompt, QuestionList.model_json_schema())
    return QuestionList.model_validate_json(answer).model_dump()["questions"]
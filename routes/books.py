from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile

from core.database import get_connection
from schemas.common import success
from services.book_service import save_book
from services.pdf_service import get_page_text

router = APIRouter()


@router.post("/books", status_code=201)
def upload_book(
    class_level: int = Form(),
    name: str = Form(),
    file: UploadFile = File(),
    conn=Depends(get_connection),
):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(422, "Only PDF files are allowed")
    book = save_book(conn, class_level, name, file)
    return success(book, "Book uploaded successfully", 201)


@router.get("/books")
def list_books(class_level: int, conn=Depends(get_connection)):
    books = conn.execute(
        "SELECT id, class_level, name FROM books WHERE class_level = %s ORDER BY name",
        (class_level,),
    ).fetchall()
    return success(books, "Books fetched successfully")


@router.get("/books/{book}/pages/{page}")
def read_page(book: str, page: int):
    try:
        text = get_page_text(book, page)
    except ValueError as exc:
        raise HTTPException(404, str(exc))
    return success({"book": book, "page": page, "text": text}, "Page fetched successfully")
from pathlib import Path

import pymupdf
from fastapi import HTTPException

from core.config import settings
from services.embedding_service import embed


def save_book(conn, class_level, name, file):
    old = conn.execute(
        "SELECT id FROM books WHERE class_level = %s AND name = %s",
        (class_level, name),
    ).fetchone()
    if old:
        raise HTTPException(409, "Book already exists")

    folder = Path(settings.books_dir)
    folder.mkdir(exist_ok=True)
    file_name = f"class{class_level}_{Path(file.filename).name}"
    path = folder / file_name
    path.write_bytes(file.file.read())

    pages = []
    with pymupdf.open(path) as pdf:
        for number, page in enumerate(pdf, start=1):
            text = page.get_text().replace("\x00", "").replace("\uf02e", "").strip()
            if text:
                pages.append((number, text))
    if not pages:
        raise HTTPException(422, "No text found in this PDF")

    book = conn.execute(
        "INSERT INTO books (class_level, name, file_name) "
        "VALUES (%s, %s, %s) RETURNING id, class_level, name",
        (class_level, name, file_name),
    ).fetchone()

    for start in range(0, len(pages), 20):
        batch = pages[start:start + 20]
        vectors = embed([text for number, text in batch])
        for (number, text), vector in zip(batch, vectors):
            conn.execute(
                "INSERT INTO chunks (book_id, page, text, embedding) "
                "VALUES (%s, %s, %s, %s::vector)",
                (book["id"], number, text, str(vector)),
            )

    book["pages"] = len(pages)
    return book
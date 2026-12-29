from pathlib import Path

import pymupdf

BOOKS_DIR = Path("books")


def get_page_text(book: str, page: int) -> str:
    path = BOOKS_DIR / f"{Path(book).name}.pdf"
    if not path.exists():
        raise ValueError("Book not found")
    with pymupdf.open(path) as pdf:
        if page < 1 or page > len(pdf):
            raise ValueError("Page not found")
        return pdf[page - 1].get_text()
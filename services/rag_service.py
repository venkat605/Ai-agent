from services.embedding_service import embed


def search_pages(conn, book_id, topic, limit=3):
    vector = str(embed([topic])[0])
    return conn.execute(
        "SELECT page, text, embedding <=> %s::vector AS distance "
        "FROM chunks WHERE book_id = %s "
        "ORDER BY distance LIMIT %s",
        (vector, book_id, limit),
    ).fetchall()
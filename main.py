from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from psycopg import Connection
from core.errors import add_error_handlers

from core.database import get_connection, pool
from routes.ask import router as ask_router
from routes.books import router as books_router
from routes.questions import router as questions_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open(wait=True)
    yield
    pool.close()


app = FastAPI(title="Question Paper API", lifespan=lifespan)

add_error_handlers(app)

app.include_router(ask_router)
app.include_router(books_router)
app.include_router(questions_router)


@app.get("/health")
def health(conn: Connection = Depends(get_connection)):
    row = conn.execute(
        "SELECT extversion FROM pg_extension WHERE extname = 'vector'"
    ).fetchone()
    return {"database": "ok", "pgvector": row["extversion"] if row else None}
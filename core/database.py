from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

from core.config import settings

pool = ConnectionPool(
    conninfo=settings.database_url,
    min_size=settings.db_pool_min,
    max_size=settings.db_pool_max,
    kwargs={"row_factory": dict_row},
    open=False,
)


def get_connection():
    with pool.connection() as conn:
        yield conn
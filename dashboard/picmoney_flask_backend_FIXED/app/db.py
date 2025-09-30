from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

db_engine: Engine | None = None

def init_db(database_url: str) -> Engine:
    global db_engine
    if db_engine is None:
        db_engine = create_engine(database_url, future=True)
        with db_engine.begin() as conn:
            conn.execute(text("PRAGMA foreign_keys = ON;"))
    return db_engine

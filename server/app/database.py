
import psycopg2

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://postgres:postgres@127.0.0.1:5432/kudos_wall"

engine = create_engine(
    DATABASE_URL,
    echo=False
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db_connection():
    conn = psycopg2.connect(
        host="127.0.0.1",
        port=5432,
        database="kudos_wall",
        user="postgres",
        password="postgres"
    )

    return conn

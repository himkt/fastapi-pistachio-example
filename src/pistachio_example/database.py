import os
from collections.abc import Generator

from sqlalchemy import make_url
from sqlmodel import Session, create_engine

engine = create_engine(make_url(os.environ["DATABASE_URL"]).set(drivername="postgresql+psycopg"))


def get_db_session() -> Generator[Session]:
    with Session(engine) as session:
        yield session

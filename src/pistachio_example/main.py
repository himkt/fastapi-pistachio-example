from collections.abc import Sequence
from typing import Annotated

from fastapi import Depends, FastAPI
from sqlmodel import Session, select

from pistachio_example.database import get_db_session
from pistachio_example.models import Item

app = FastAPI()


@app.get("/items")
def list_items(session: Annotated[Session, Depends(get_db_session)]) -> Sequence[Item]:
    return session.exec(select(Item).order_by(Item.id)).all()

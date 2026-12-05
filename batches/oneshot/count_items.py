"""Print the number of active and archived items as JSON.

    mise run oneshot batches/oneshot/count_items.py
"""

import json
from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, func, select

from pistachio_example.database import get_db_session
from pistachio_example.models import Item


def main(session: Annotated[Session, Depends(get_db_session)]) -> None:
    counts = {"active": 0, "archived": 0}
    for archived, count in session.exec(select(Item.archived, func.count()).group_by(Item.archived)):
        counts["archived" if archived else "active"] = count
    print(json.dumps(counts))

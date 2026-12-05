"""Add an item and print it as JSON.

    mise run oneshot -- batches/oneshot/add_item.py -- --name apple
"""

import argparse
from typing import Annotated

from fastapi import Depends
from fastapi_oneshot import get_argv
from sqlmodel import Session

from pistachio_example.database import get_db_session
from pistachio_example.models import Item


def main(session: Annotated[Session, Depends(get_db_session)], argv: Annotated[list[str], Depends(get_argv)]) -> None:
    parser = argparse.ArgumentParser(prog="add_item")
    parser.add_argument("--name", required=True)
    args = parser.parse_args(argv)

    item = Item(name=args.name)
    session.add(item)
    session.commit()
    session.refresh(item)
    print(item.model_dump_json())

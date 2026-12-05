from sqlmodel import Field, SQLModel

__all__ = ["Item"]


class Item(SQLModel, table=True):
    __tablename__ = "item"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=255)
    archived: bool = Field(default=False)

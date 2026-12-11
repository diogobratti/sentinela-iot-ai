from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Todo

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get(
    "/",
    # summary="Get all todos",
    description="Retrieve a list of all todos",
)
def get_todos(
    db: Annotated[Session, Depends(get_db)],
) -> list[dict[str, int | str]]:
    todos = db.scalars(select(Todo))
    return [{"id": todo.id, "title": todo.title} for todo in todos]

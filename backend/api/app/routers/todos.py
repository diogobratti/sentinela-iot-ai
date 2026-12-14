from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.todo import Todo
from app.schemas.todo import TodoRead, TodoCreate

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get(
    "/",
    # summary="Get all todos",
    description="Retrieve a list of all todos",
    response_model=list[TodoRead]
)
def get_todos(
    db: Annotated[Session, Depends(get_db)],
) -> list[Todo]:
    # todos = db.scalars(select(Todo))
    # return [{"id": todo.id, "title": todo.title} for todo in todos]
    return list(db.scalars(select(Todo)))

@router.post("/", response_model=TodoRead, status_code=201)
def create_todo(
    dados: TodoCreate,
    db: Annotated[Session, Depends(get_db)]
) -> Todo:
    todo = Todo(title=dados.title)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

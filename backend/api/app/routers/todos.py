from fastapi import APIRouter

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("/")
def get_todos() -> list[dict[str, str]]:
    return [{"id": "1", "title": "Sample Todo"}]

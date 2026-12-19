from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.role import Role
from app.schemas.role import RoleRead

router = APIRouter(prefix="/roles", tags=["roles"])


@router.get("/mine", response_model=RoleRead)
def read_mine(db: Annotated[Session, Depends(get_db)]) -> Role:
    # TODO: trazer o papel do usuário autenticado
    return db.query(Role).first()

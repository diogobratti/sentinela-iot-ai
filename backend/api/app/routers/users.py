from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.role import Role
from app.models.user import User
from app.schemas.role import RoleRead
from app.schemas.user import UserRead

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserRead)
def read_me(db: Annotated[Session, Depends(get_db)]) -> User:
    # TODO: trazer o usuário autenticado
    return db.query(User).first()


@router.get("/me/roles", response_model=list[RoleRead])
def read_my_roles(db: Annotated[Session, Depends(get_db)]) -> list[Role]:
    # TODO: trazer os perfis dousuário autenticado
    user = db.query(User).first()
    return user.roles if user else []

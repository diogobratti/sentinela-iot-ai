from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class RoleCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=1000)


class RoleUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=1000)

    @field_validator("name", mode="before")
    def check_not_empty(cls, v) -> str:
        if v is None:
            raise ValueError("Campo não pode ser nulo")
        if isinstance(v, str) and not v.strip():
            raise ValueError("Campo não pode ser vazio")
        return v


class RoleRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime

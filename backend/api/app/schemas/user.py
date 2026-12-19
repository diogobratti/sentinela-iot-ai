from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, SecretStr, field_validator


class UserCreate(BaseModel):
    username: str = Field(min_length=1, max_length=255)
    email: EmailStr
    full_name: str = Field(min_length=1, max_length=255)
    password: SecretStr = Field(min_length=8, max_length=255)


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=1, max_length=255)
    email: EmailStr | None = None
    full_name: str | None = Field(default=None, min_length=1, max_length=255)

    @field_validator("username", "email", "full_name", mode="before")
    def check_not_empty(cls, v) -> str:
        if v is None:
            raise ValueError("Campo não pode ser nulo")
        if isinstance(v, str) and not v.strip():
            raise ValueError("Campo não pode ser vazio")
        return v


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: EmailStr
    full_name: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

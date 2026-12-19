import os

from fastapi import FastAPI

from app.routers import todos, users

title = "API Sentinela IoT AI"
description = (
    "A ideia é servir como um processador dos sensores IoT e tratar os dados com IA."
)

app = FastAPI(
    title=title, description=description, version=os.getenv("VERSION", "1.0.0")
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {"title": title, "description": description}


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(todos.router)
app.include_router(users.router)

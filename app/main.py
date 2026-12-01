from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.db.db import Base, engine
from app.api import books, categories


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Создаём таблицы, если их ещё нет
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Book Catalog API",
    description="REST API для работы с книгами и категориями",
    version="1.0.0",
    lifespan=lifespan,
)


# Подключаем роутеры
app.include_router(categories.router)
app.include_router(books.router)


@app.get("/health", tags=["Health"])
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected",
        }

    except SQLAlchemyError as error:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        ) from error

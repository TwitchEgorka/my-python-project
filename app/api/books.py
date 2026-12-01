from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    status,
)
from sqlalchemy.orm import Session

from app.db.db import get_db
from app.db import crud
from app.schemas import BookCreate, BookUpdate, BookResponse


router = APIRouter(
    prefix="/books",
    tags=["Books"],
)


# Получение всех книг с возможностью фильтрации
@router.get("/", response_model=list[BookResponse])
def get_books(
    category_id: int | None = Query(default=None, gt=0),
    db: Session = Depends(get_db),
):
    if category_id is not None:
        category = crud.get_category(db, category_id)

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Category not found",
            )

        return crud.get_books_by_category(db, category_id)

    return crud.get_books(db)


# Получение книги по ID
@router.get("/{book_id}", response_model=BookResponse)
def get_book(
    book_id: int,
    db: Session = Depends(get_db),
):
    book = crud.get_book(db, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found",
        )

    return book


# Создание книги
@router.post(
    "/",
    response_model=BookResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_book(
    book: BookCreate,
    db: Session = Depends(get_db),
):
    category = crud.get_category(db, book.category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found",
        )

    return crud.create_book(
        db=db,
        title=book.title,
        description=book.description,
        price=book.price,
        url=book.url,
        category_id=book.category_id,
    )


# Обновление книги
@router.put("/{book_id}", response_model=BookResponse)
def update_book(
    book_id: int,
    book: BookUpdate,
    db: Session = Depends(get_db),
):
    existing = crud.get_book(db, book_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found",
        )

    updates = book.model_dump(exclude_unset=True)

    if any(value is None for value in updates.values()):
        raise HTTPException(
            status_code=422,
            detail="Fields cannot be null",
        )

    if "category_id" in updates:
        category = crud.get_category(db, updates["category_id"])

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Category not found",
            )

    return crud.update_book(db, book_id, **updates)


# Удаление книги
@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_book(
    book_id: int,
    db: Session = Depends(get_db),
):
    deleted = crud.delete_book(db, book_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Book not found",
        )

    return None

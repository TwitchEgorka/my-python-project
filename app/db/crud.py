from decimal import Decimal

from sqlalchemy.orm import Session

from app.db.models import Book, Category


# =========================
# CRUD для категорий
# =========================

def create_category(db: Session, title: str):
    category = Category(title=title)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def get_category(db: Session, category_id: int):
    return db.query(Category).filter(
        Category.id == category_id
    ).first()


def get_category_by_title(db: Session, title: str):
    return db.query(Category).filter(
        Category.title == title
    ).first()


def get_categories(db: Session):
    return db.query(Category).order_by(Category.id).all()


def update_category(db: Session, category_id: int, title: str):
    category = get_category(db, category_id)

    if category is None:
        return None

    category.title = title
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category_id: int):
    category = get_category(db, category_id)

    if category is None:
        return False

    db.delete(category)
    db.commit()
    return True


# =========================
# CRUD для книг
# =========================

def create_book(
    db: Session,
    title: str,
    description: str,
    price,
    url: str,
    category_id: int,
):
    book = Book(
        title=title,
        description=description,
        price=Decimal(str(price)),
        url=url,
        category_id=category_id,
    )

    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def get_book(db: Session, book_id: int):
    return db.query(Book).filter(
        Book.id == book_id
    ).first()


def get_book_by_title(
    db: Session,
    title: str,
    category_id: int = None,
):
    query = db.query(Book).filter(Book.title == title)

    if category_id is not None:
        query = query.filter(Book.category_id == category_id)

    return query.first()


def get_books(db: Session):
    return db.query(Book).order_by(Book.id).all()


def get_books_by_category(db: Session, category_id: int):
    return db.query(Book).filter(
        Book.category_id == category_id
    ).order_by(Book.id).all()


def update_book(db: Session, book_id: int, **kwargs):
    book = get_book(db, book_id)

    if book is None:
        return None

    allowed_fields = {
        "title",
        "description",
        "price",
        "url",
        "category_id",
    }

    for field, value in kwargs.items():
        if field in allowed_fields:
            if field == "price":
                value = Decimal(str(value))

            setattr(book, field, value)

    db.commit()
    db.refresh(book)
    return book


def delete_book(db: Session, book_id: int):
    book = get_book(db, book_id)

    if book is None:
        return False

    db.delete(book)
    db.commit()
    return True

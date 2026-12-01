from decimal import Decimal

from app.db.db import Base, engine, SessionLocal
from app.db import crud
from app.db.models import Book, Category


def init_db():
    # Создание таблиц
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    categories_data = {
        "Программирование": [
            {
                "title": "Чистый код",
                "description": "Практические советы по написанию качественного кода.",
                "price": Decimal("1500.00"),
            },
            {
                "title": "Изучаем Python",
                "description": "Учебник по программированию на Python.",
                "price": Decimal("1200.00"),
            },
            {
                "title": "Изучаем SQL",
                "description": "Руководство по работе с реляционными базами данных.",
                "price": Decimal("950.00"),
            },
        ],
        "Художественная литература": [
            {
                "title": "Мастер и Маргарита",
                "description": "Роман Михаила Булгакова.",
                "price": Decimal("700.00"),
            },
            {
                "title": "Преступление и наказание",
                "description": "Роман Федора Достоевского.",
                "price": Decimal("650.00"),
            },
            {
                "title": "1984",
                "description": "Роман Джорджа Оруэлла.",
                "price": Decimal("800.00"),
            },
        ],
    }

    try:
        for category_title, books in categories_data.items():

            category = crud.get_category_by_title(
                db,
                category_title,
            )

            if category is None:
                category = crud.create_category(
                    db,
                    category_title,
                )
                print(f"Создана категория: {category.title}")

            for book_data in books:
                existing_book = crud.get_book_by_title(
                    db,
                    book_data["title"],
                    category.id,
                )

                if existing_book is None:
                    crud.create_book(
                        db=db,
                        title=book_data["title"],
                        description=book_data["description"],
                        price=book_data["price"],
                        url="",
                        category_id=category.id,
                    )
                    print(f"Добавлена книга: {book_data['title']}")

        print("\nБаза данных успешно заполнена!")

    finally:
        db.close()


if __name__ == "__main__":
    init_db()

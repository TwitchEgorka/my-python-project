from app.db.db import SessionLocal
from app.db import crud


def main():
    db = SessionLocal()

    try:
        categories = crud.get_categories(db)

        print("=" * 60)
        print("             КАТАЛОГ КНИГ")
        print("=" * 60)

        if not categories:
            print("В базе данных пока нет категорий.")
            return

        for category in categories:
            print(f"\nКАТЕГОРИЯ: {category.title}")
            print("-" * 60)

            books = crud.get_books_by_category(
                db,
                category.id,
            )

            for book in books:
                print(f"Название: {book.title}")
                print(f"Описание: {book.description}")
                print(f"Цена: {book.price:.2f} руб.")
                print(f"Ссылка: {book.url or 'не указана'}")
                print("-" * 40)

        print("\nВсего категорий:", len(categories))
        print("Всего книг:", len(crud.get_books(db)))

    finally:
        db.close()


if __name__ == "__main__":
    main()

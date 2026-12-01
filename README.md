# PostgreSQL Book Catalog

Учебный проект по работе с PostgreSQL в Python
с использованием SQLAlchemy.

## Технологии

- Python
- PostgreSQL
- SQLAlchemy
- psycopg2-binary
- python-dotenv

## Структура проекта

- app/__init__.py
- app/main.py
- app/init_db.py
- app/db/db.py
- app/db/models.py
- app/db/crud.py
- examples/
- requirements.txt
- .env.example
- .gitignore

## Установка

Создайте виртуальное окружение:

    python3 -m venv venv
    source venv/bin/activate

Установите зависимости:

    pip install -r requirements.txt

## Настройка базы данных

Создайте PostgreSQL пользователя octagon
и базу данных octagon_db.

Создайте файл .env на основе .env.example
и заполните параметры подключения.

## Запуск приложения

Заполнение базы данных:

    python -m app.init_db

Вывод книг:

    python -m app.main

## Структура базы данных

### categories
- id
- title

### books
- id
- title
- description
- price
- url
- category_id

## CRUD

Для категорий и книг реализованы:

- Create — создание.
- Read — чтение.
- Update — обновление.
- Delete — удаление.

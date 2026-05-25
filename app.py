from flask import Flask

app = Flask(__name__)

books = [
    {
        "id": 1,
        "title": "Война и мир",
        "author": "Лев Толстой",
        "genre": "Роман",
        "year": 1869,
        "description": "Эпический роман о российском обществе во время Отечественной войны 1812 года.",
    },
    {
        "id": 2,
        "title": "Преступление и наказание",
        "author": "Фёдор Достоевский",
        "genre": "Роман",
        "year": 1866,
        "description": "История студента Родиона Раскольникова и его нравственного выбора.",
    },
    {
        "id": 3,
        "title": "Мастер и Маргарита",
        "author": "Михаил Булгаков",
        "genre": "Фантастический роман",
        "year": 1967,
        "description": "Роман о Москве, Понтии Пилате, любви и силе творчества.",
    },
    {
        "id": 4,
        "title": "Евгений Онегин",
        "author": "Александр Пушкин",
        "genre": "Роман в стихах",
        "year": 1833,
        "description": "История Евгения Онегина, Татьяны Лариной и русского дворянского общества.",
    },
]


@app.route("/")
def index():
    return """
    <!doctype html>
    <html lang="ru">
    <head>
        <meta charset="utf-8">
        <title>Библиотека книг</title>
        <link rel="stylesheet" href="/static/css/style.css">
    </head>
    <body>
        <h1>Библиотека книг</h1>
        <img src="/static/images/placeholder.png" alt="Placeholder">
    </body>
    </html>
    """


@app.route("/books")
def books_list():
    items = "".join(f"<li>{book['title']}</li>" for book in books)

    return f"""
    <!doctype html>
    <html lang="ru">
    <head>
        <meta charset="utf-8">
        <title>Книги</title>
        <link rel="stylesheet" href="/static/css/style.css">
    </head>
    <body>
        <h1>Список книг</h1>
        <ol>{items}</ol>
    </body>
    </html>
    """


@app.route("/books/<int:book_id>")
def book_detail(book_id):
    book = next((book for book in books if book["id"] == book_id), None)

    if book is None:
        return "Книга не найдена", 404

    return f"""
    <!doctype html>
    <html lang="ru">
    <head>
        <meta charset="utf-8">
        <title>{book['title']}</title>
        <link rel="stylesheet" href="/static/css/style.css">
    </head>
    <body>
        <h1>{book['title']}</h1>
        <p><strong>Автор:</strong> {book['author']}</p>
        <p><strong>Жанр:</strong> {book['genre']}</p>
        <p><strong>Год:</strong> {book['year']}</p>
        <p><strong>Описание:</strong> {book['description']}</p>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)

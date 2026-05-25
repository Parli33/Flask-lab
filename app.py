from flask import Flask

app = Flask(__name__)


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


if __name__ == "__main__":
    app.run(debug=True)

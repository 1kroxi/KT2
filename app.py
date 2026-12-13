from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "library-secret-key"

# Хранилище книг (список словарей)
books = [
    {"id": 1, "title": "Барбарики", "author": "Крендель.М", "year": 2233, "genre": "Роман"},
    {"id": 2, "title": "Как стать Бананом", "author": "Карасиков.А", "year": 2026, "genre": "Детектив"},
    {"id": 3, "title": "1984", "author": "Дж. Оруэлл", "year": 1949, "genre": "Антиутопия"},
]

next_id = 4


def get_book(book_id):
    return next((b for b in books if b["id"] == book_id), None)


@app.route("/")
def index():
    query = request.args.get("q", "").strip().lower()
    if query:
        filtered = [b for b in books if query in b["title"].lower()]
    else:
        filtered = books
    return render_template("index.html", books=filtered, query=query)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        global next_id
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        year = request.form.get("year", "").strip()
        genre = request.form.get("genre", "").strip()

        if not title or not author:
            flash("Название и автор обязательны!", "error")
            return redirect(url_for("add"))

        books.append({
            "id": next_id,
            "title": title,
            "author": author,
            "year": int(year) if year.isdigit() else None,
            "genre": genre or "Не указан"
        })
        next_id += 1
        flash(f"Книга «{title}» успешно добавлена", "success")
        return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit(book_id):
    book = get_book(book_id)
    if not book:
        flash("Книга не найдена", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        year = request.form.get("year", "").strip()
        genre = request.form.get("genre", "").strip()

        if not title or not author:
            flash("Название и автор обязательны!", "error")
            return redirect(url_for("edit", book_id=book_id))

        book["title"] = title
        book["author"] = author
        book["year"] = int(year) if year.isdigit() else None
        book["genre"] = genre or "Не указан"
        flash("Книга успешно обновлена", "success")
        return redirect(url_for("index"))

    return render_template("edit.html", book=book)


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete(book_id):
    book = get_book(book_id)
    if book:
        books.remove(book)
        flash(f"Книга «{book['title']}» удалена", "success")
    else:
        flash("Книга не найдена", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
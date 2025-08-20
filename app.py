from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

books = []
book_id_counter = 1

class BookListResource(Resource):
    def get(self):
        """Get all books (filter by ?author=xyz if provided)"""
        author_filter = request.args.get("author")
        if author_filter:
            filtered_books = [book for book in books if book["author"].lower() == author_filter.lower()]
            return filtered_books, 200
        return books, 200

    def post(self):
        """Add a new book"""
        global book_id_counter
        data = request.get_json(silent=True) or {}

        if not data.get("title") or not data.get("author") or not data.get("year"):
            return {"error": "title, author, and year are required"}, 400

        new_book = {
            "id": book_id_counter,
            "title": data["title"],
            "author": data["author"],
            "year": data["year"]
        }
        books.append(new_book)
        book_id_counter += 1
        return new_book, 201


class BookResource(Resource):
    def get(self, id):
        """Get a single book by ID"""
        for book in books:
            if book["id"] == id:
                return book, 200
        return {"error": "Book not found"}, 404

    def put(self, id):
        """Update a book"""
        data = request.get_json(silent=True) or {}
        for book in books:
            if book["id"] == id:
                book["title"] = data.get("title", book["title"])
                book["author"] = data.get("author", book["author"])
                book["year"] = data.get("year", book["year"])
                return book, 200
        return {"error": "Book not found"}, 404

    def delete(self, id):
        """Delete a book"""
        for book in books:
            if book["id"] == id:
                books.remove(book)
                return {"message": "Book deleted"}, 200
        return {"error": "Book not found"}, 404

api.add_resource(BookListResource, "/books")
api.add_resource(BookResource, "/books/<int:id>")


if __name__ == "__main__":
    app.run(debug=True)

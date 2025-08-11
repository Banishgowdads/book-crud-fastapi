from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Fake database
books_db = []

# Data model for request body
class Book(BaseModel):
    title: str
    author: str
    year: int
    genre: Optional[str] = None

from fastapi.responses import FileResponse
import os

@app.get("/")
def home():
    return FileResponse(os.path.join(os.path.dirname(__file__), "frontend.html"))


# 1️⃣ Create a book (Request Body)
@app.post("/books/")
def create_book(book: Book):
    books_db.append(book)
    return {"message": "Book added successfully", "book": book}


# 2️⃣ Read all books
@app.get("/books/")
def get_books():
    return books_db


# 3️⃣ Read one book (Path Param)
@app.get("/books/{book_id}")
def get_book(book_id: int):
    if book_id < len(books_db):
        return books_db[book_id]
    return {"error": "Book not found"}


# 4️⃣ Update a book (Path Param + Request Body)
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    if book_id < len(books_db):
        books_db[book_id] = updated_book
        return {"message": "Book updated", "book": updated_book}
    return {"error": "Book not found"}


# 5️⃣ Delete a book (Path Param)
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    if book_id < len(books_db):
        deleted = books_db.pop(book_id)
        return {"message": "Book deleted", "book": deleted}
    return {"error": "Book not found"}

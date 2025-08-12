# 📚 FastAPI Books CRUD Application

A simple **FastAPI** application with a minimal **HTML + JavaScript frontend** to manage a collection of books.  
You can **Add**, **View**, **Update**, and **Delete** books — all running locally.

---

## 🚀 Features
- **Backend** built with [FastAPI](https://fastapi.tiangolo.com/).
- **Frontend** in plain HTML + JavaScript (no frameworks needed).
- **REST API** with:
  - Create a book
  - View all books
  - View a single book
  - Update a book
  - Delete a book (via dropdown/popup in the frontend)
- Simple in-memory "database" (list) — no external DB setup required.

---

## 📂 Project Structure
project/
│── main.py # FastAPI backend
│── frontend.html # Frontend UI
│── README.md # This file

---

## 🛠 Installation & Setup

1️⃣ Clone the repository
git clone https://github.com/Banishgowdads/book-crud-fastapi.git
cd books-crud-fastapi

virtual enviroment is optional
2️⃣ Create a virtual environment & install dependencies
python -m venv venv
source venv/bin/activate   # On Mac/Linux
venv\Scripts\activate      # On Windows

pip install fastapi uvicorn pydantic

3️⃣ Run the FastAPI server
uvicorn main:app --reload
The backend will be available at:
👉 http://127.0.0.1:8000

🎨 Frontend
Simply open frontend.html in your browser.
Or navigate to the backend root URL — FastAPI will serve it automatically at:

👉 http://127.0.0.1:8000/

📌 API Endpoints
Method	Endpoint	Description	Request Body (JSON)
POST	/books/	Add a new book	{ "title": "", "author": "", "year": 2025, "genre": "" }
GET	/books/	Get all books	-
GET	/books/{id}	Get a single book	-
PUT	/books/{id}	Update a book	{ "title": "", "author": "", "year": 2025, "genre": "" }
DELETE	/books/{id}	Delete a book	-

📷 Preview
Add Book Form	Books List with Delete Dropdown

🧾 License
This project is licensed under the MIT License.
Feel free to use and modify it.

💡 Notes
This uses an in-memory list as a database. Data resets every time the server restarts.

To make it persistent, connect to a database like SQLite, PostgreSQL, or MongoDB.

Author: Your Name ✨
📧 banishdsgowda@gmail.com
🐙 GitHub: @banishgowdads
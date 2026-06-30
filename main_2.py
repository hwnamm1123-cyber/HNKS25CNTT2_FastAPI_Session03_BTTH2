from fastapi import FastAPI
app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": True
    }
]

@app.get("/books/available")
def book_statistics():
    available_books = []
    for value in books:
        if value["is_available"]:
            available_books.books.append(value)
    return {
        "available_books": available_books,
    }

@app.get("/books/borowwed")
def books_categories():
    borrowed_books = []
    for value in books:
        if not value["is_available"]:
            borrowed_books.append(value)
    return {
    "available_books": borrowed_books,
    }
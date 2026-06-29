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


@app.get("/books/statistics")
def get_books_statistics():
    return {
        'total_books': len(books),
        'available_books': len([book for book in books if book['is_available']]),
        'borrowed_books': len([book for book in books if not book['is_available']])
    }
    

@app.get("/books/categories")
def get_books_category():
    list_category = [book['category'] for book in books]
    set_category = set(list_category)
    return set_category


@app.get("/books/latest")
def get_books_latest():
    if not books:
        return {
            "message": "No books available"
            }
    else:
        max_year = max([book['year'] for book in books])
        max_year_book = [book for book in books if book['year'] == max_year]
        return max_year_book

    
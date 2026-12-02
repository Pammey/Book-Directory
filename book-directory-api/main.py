from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def welcome():
    return {"message": "Welcome to Pammey's Book Directory API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

books = {
    "Things Fall Apart": {
        "author": "Chinua Achebe",
        "publication_year": 1958
    },

    "Purple Hibiscus": {
        "author": "Chimamanda Ngozi Adichie",
        "publication_year": 2003
    },

    "Half of a Yellow Sun": {
        "author": "Chimamanda Ngozi Adichie",
        "publication_year": 2006
    },

    "The River Between": {
        "author": "Ngugi wa Thiong'o",
        "publication_year": 1965
    }
}

@app.get("/books")
def get_books():
    return books

@app.get("/books/{book_title}")
def get_book(book_title: str):

    if book_title in books:
        return {
            "count": books[book_title],
            "title": book_title,
            "author": books[book_title]["author"],
            "publication_year": books[book_title]["publication_year"]
        }

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )
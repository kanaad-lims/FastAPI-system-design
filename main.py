from fastapi import FastAPI
from fastapi import Request
import asyncio
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi import HTTPException, status, Depends
from schemas import BookCreate, BookResponse
from datetime import datetime
from typing import Annotated
from sqlalchemy import select
from sqlalchemy.orm import Session
import models
from database import Base, engine, get_db
from schemas import UserCreate, UserResponse

Base.metadata.create_all(bind=engine) # idempotent operation


# with open(r'D:\fastapi-SD\content.json', "r", encoding='utf-8') as file:
#     books = json.load(file)

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


# ---------------------------------
# Uses frontend templates.
# ---------------------------------

@app.get("/", include_in_schema=False)
def root():
    return {"Book Library"}

@app.get("/books", include_in_schema=False)
def home(request: Request, db: Annotated[Session, Depends(get_db)]): 
    result = db.execute(select(models.Book))
    books = result.scalars().all()
    return templates.TemplateResponse(
        "home.html",
        {"request": request, "books": books}
    )

@app.get("/books/{book_id}", include_in_schema=False)
def get_book(request: Request, book_id: int, db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(models.Book).where(models.Book.id == book_id))
    book = result.scalars().first()
    if book:
        return templates.TemplateResponse(
            request,
            "book.html",
            {"book": book}
        )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Found!")

@app.get("/users/{user_id}/books", include_in_schema=False)
def get_user_books(request: Request, user_id: int, db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(models.User).where(models.User.id == user_id))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found!")
    result = db.execute(select(models.Book).where(models.Book.user_id == user_id))
    books = result.scalars().all()
    return templates.TemplateResponse(
        request,
        "user_books.html",
        {"books": books, "user": user}
    )

# ---------------------------------
# Apis Without pydantic schemas
# ---------------------------------

# @app.get("/api/books")
# def books_list():
#     return books

# @app.get("/api/books/{book_id}")
# def get_book(book_id: int):
#     for book in books:
#         if book.get("id") == book_id:
#             return book
#     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Found!")


# -------------------------------------
# Apis With pydantic schemas
# Returning books using pydantic model
# -------------------------------------

@app.get("/api/books", response_model=list[BookResponse])
def get_all_books(db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(models.Book))
    all_books = result.scalars().all()
    return all_books

@app.get("/api/users", response_model=list[UserResponse])
def get_all_users(db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(models.User))
    all_users = result.scalars().all()
    return all_users

@app.get("/api/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(models.Book).where(models.Book.id == book_id))
    existing_book = result.scalars().first()

    if existing_book:
        return existing_book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found!")
    

@app.get("/api/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(models.User).where(models.User.id == user_id))
    existing_user = result.scalars().first()
    
    if existing_user:
        return existing_user
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

@app.get("/api/users/{user_id}/books", response_model=list[BookResponse])
def get_user_books(user_id: int, db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(models.User).where(models.User.id == user_id))
    existing_user = result.scalars().first()

    if not existing_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    result = db.execute(select(models.Book).where(models.Book.user_id == user_id)) # user is matched and exists
    books = result.scalars().all()
    return books

# creating new books
@app.post("/api/create", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(models.User).where(models.User.id == book.user_id))
    existing_user = result.scalars().first()
    if not existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User does not exist!")

    new_book = models.Book(
        title = book.title,
        content = book.content,
        user_id = book.user_id,
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book
    
    

# creating new users
@app.post("/api/create_user", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Annotated[Session, Depends(get_db)]):

    # checking for duplicate usernames
    result = db.execute(select(models.User).where(models.User.username == user.username),)
    existing_user = result.scalars().first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
                            detail="Username already exists.",
                            )

    # checking for duplicate emails
    result_email = db.execute(select(models.User).where(models.User.email == user.email))
    existing_email = result_email.scalars().first()
    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
                            detail="Email already exists.",
                            )
    
    new_user = models.User(
        username=user.username,
        email = user.email,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
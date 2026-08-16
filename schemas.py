from __future__ import annotations
from pydantic import BaseModel, ConfigDict, Field, EmailStr
from datetime import datetime


class UserBaseClass(BaseModel):
    username: str = Field(min_length=1, max_length=100, description="Name of the user.")
    email: EmailStr = Field(min_length=1, description="Email Address")

class UserCreate(UserBaseClass):
    pass

class UserResponse(UserBaseClass):
    model_config = ConfigDict(from_attributes=True)

    id: int
    #books: list[BookResponse] = []


class BookBaseClass(BaseModel):
    title: str = Field(min_length=1, max_length=100, description="Title of the book")
    content: str = Field(min_length=1, max_length=500, description="Content of the book")
    

class BookCreate(BookBaseClass):
    user_id: int # TEMPORARY
    # no additional fields are needed for creating a book, as the base class already includes title, author, and content.

class BookResponse(BookBaseClass):
    model_config = ConfigDict(from_attributes=True)

    #Adding additional fields returned in the response
    id: int
    user_id: int
    date_created: datetime
    author: UserResponse
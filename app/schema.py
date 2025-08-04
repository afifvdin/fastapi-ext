from typing import Optional

from pydantic import BaseModel, Field


class User(BaseModel):
    name: str = Field(..., description="Your name")
    email: str = Field(..., description="Your email address")
    password: str = Field(..., description="Password")


class Product(BaseModel):
    id: int = Field(..., description="Product ID")
    name: str = Field(..., description="Product name")
    price: float = Field(..., description="Product price")
    description: str = Field(..., description="Product description")
    category: Optional[str] = Field(None, description="Product category")


class NoteCreate(BaseModel):
    title: str = Field(..., description="Title of the note")
    content: str = Field(..., description="Content of the note")


class NoteRead(BaseModel):
    id: int = Field(..., description="Id of the note")
    title: str = Field(..., description="Title of the note")

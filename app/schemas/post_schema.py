# app/schemas/post_schema.py
from pydantic import BaseModel, Field


class PostCreate(BaseModel):
    title: str = Field(min_length=3)
    content: str


class PostResponse(BaseModel):
    id: str
    title: str
    content: str

# app/services/post_service.py
from fastapi import HTTPException
from app.models.post_model import PostModel
from app.repositories.post_repository import PostRepository


class PostService:

    def __init__(self, repo: PostRepository):
        self.repo = repo

    async def create_post(self, title: str, content: str) -> dict:
        post = PostModel(title=title, content=content)
        post_id = await self.repo.create(post)
        return {"id": post_id, "title": title, "content": content}

    async def get_post(self, post_id: str) -> dict:
        post = await self.repo.get_by_id(post_id)
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        return post

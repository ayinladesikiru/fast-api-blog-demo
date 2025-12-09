# app/routes/post_routes.py
from fastapi import APIRouter, Depends
from app.schemas.post_schema import PostCreate, PostResponse
from app.services.post_service import PostService
from app.repositories.post_repository import PostRepository


router = APIRouter(prefix="/posts", tags=["Posts"])


def get_post_service():
    return PostService(PostRepository())


@router.post("/", response_model=PostResponse)
async def create_post(payload: PostCreate, service: PostService = Depends(get_post_service)):
    return await service.create_post(payload.title, payload.content)


@router.get("/{post_id}", response_model=PostResponse)
async def get_post(post_id: str, service: PostService = Depends(get_post_service)):
    return await service.get_post(post_id)

from fastapi import FastAPI
from app.routes.post_routes import router as post_router

app = FastAPI(title="Blog API", version="1.0")

app.include_router(post_router)

from fastapi.routing import APIRouter
from app.api.v1.endpoints import users, blogs

api_router = APIRouter()

api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(blogs.router, prefix="/blogs", tags=["Blogs"])

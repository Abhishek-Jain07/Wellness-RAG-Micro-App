
from fastapi import APIRouter
from app.api.v1.endpoints import chat, admin

api_router = APIRouter()
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
from app.api.v1.endpoints import feedback
api_router.include_router(feedback.router, prefix="/feedback", tags=["feedback"])

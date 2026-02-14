from fastapi import APIRouter

api_router = APIRouter()

from app.api.endpoints import agents
api_router.include_router(agents.router, prefix="/agents", tags=["agents"])

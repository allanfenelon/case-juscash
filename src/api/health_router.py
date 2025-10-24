from fastapi import APIRouter
from datetime import datetime

health_router = APIRouter(prefix="/health", tags=["Health"])

@health_router.get("/")
async def health_check():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}

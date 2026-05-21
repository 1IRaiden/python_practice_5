from fastapi import FastAPI

from app.api.products import router as admin_router
from app.config import settings

app = FastAPI(
    title="Admin Panel",
    description="Admin interface for managing products in PostgreSQL",
    version="1.0.0",
)

app.include_router(admin_router)


@app.get("/health", tags=["health"])
async def health():
    return {"status": "ok", "service": "admin_panel"}

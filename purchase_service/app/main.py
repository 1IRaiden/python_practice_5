from fastapi import FastAPI

from app.api.products import router as products_router
from app.config import settings

app = FastAPI(
    title="Products Purchase Service",
    description="API for purchasing products and retrieving product information",
    version="1.0.0",
)

app.include_router(products_router)


@app.get("/health", tags=["health"])
async def health():
    return {"status": "ok", "service": "purchase_service"}

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.search import router as search_router
from app.db.elasticsearch import ensure_index, es_client


@asynccontextmanager
async def lifespan(app: FastAPI):
    await ensure_index()
    yield
    await es_client.close()


app = FastAPI(
    title="Products Search Service",
    description="Full-text search over products using Elasticsearch",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(search_router)


@app.get("/health", tags=["health"])
async def health():
    return {"status": "ok", "service": "search_service"}

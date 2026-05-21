from elasticsearch import AsyncElasticsearch
from fastapi import APIRouter, Depends, HTTPException, Query

from app.db.elasticsearch import get_es
from app.schemas.product import ProductDocument, ProductSearchResponse
from app.services.search_service import SearchService

router = APIRouter(prefix="/search", tags=["search"])


def get_search_service(es: AsyncElasticsearch = Depends(get_es)) -> SearchService:
    return SearchService(es)


@router.get("/products", response_model=list[ProductSearchResponse], summary="Search products by name or description")
async def search_products(
    query: str = Query(..., min_length=1, description="Search term"),
    service: SearchService = Depends(get_search_service),
):
    try:
        return await service.search_products(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/products", status_code=201, summary="Index a product for search")
async def save_product(
    product: ProductDocument,
    service: SearchService = Depends(get_search_service),
):
    try:
        await service.save_product(product)
        return {"message": f"Product {product.product_id} indexed successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

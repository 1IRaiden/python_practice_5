from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.product import ProductResponse, PurchaseRequest, PurchaseResponse, SearchProductResponse
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])


def get_product_service(db: AsyncSession = Depends(get_db)) -> ProductService:
    return ProductService(db)


@router.get("/{product_id}", response_model=ProductResponse, summary="Get product by ID")
async def get_product_by_id(
    product_id: int,
    service: ProductService = Depends(get_product_service),
):
    try:
        return await service.get_product_by_id(product_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/", response_model=list[ProductResponse], summary="Get all products")
async def get_all_products(
    offset: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    service: ProductService = Depends(get_product_service),
):
    return await service.get_all_products(offset=offset, limit=limit)


@router.post("/{product_id}/purchase", response_model=PurchaseResponse, summary="Purchase a product")
async def purchase_product(
    product_id: int,
    body: PurchaseRequest,
    service: ProductService = Depends(get_product_service),
):
    try:
        return await service.purchase_product(product_id, body.quantity)
    except ValueError as e:
        detail = str(e)
        status = 404 if "not found" in detail else 400
        raise HTTPException(status_code=status, detail=detail)


@router.get("/search/", response_model=list[SearchProductResponse], summary="Search products by name or description")
async def search_products(
    query: str = Query(..., min_length=1, description="Search query (name or description)"),
    service: ProductService = Depends(get_product_service),
):
    try:
        return await service.search_products(query)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Search service error: {str(e)}")

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from app.services.admin_service import AdminProductService

router = APIRouter(prefix="/admin/products", tags=["admin"])


def get_service(db: AsyncSession = Depends(get_db)) -> AdminProductService:
    return AdminProductService(db)


@router.get("/", response_model=list[ProductResponse], summary="List all products")
async def list_products(service: AdminProductService = Depends(get_service)):
    return await service.list_products()


@router.get("/{product_id}", response_model=ProductResponse, summary="Get product")
async def get_product(product_id: int, service: AdminProductService = Depends(get_service)):
    try:
        return await service.get_product(product_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", response_model=ProductResponse, status_code=201, summary="Create product")
async def create_product(
    data: ProductCreate, service: AdminProductService = Depends(get_service)
):
    return await service.create_product(data)


@router.patch("/{product_id}", response_model=ProductResponse, summary="Update product")
async def update_product(
    product_id: int, data: ProductUpdate, service: AdminProductService = Depends(get_service)
):
    try:
        return await service.update_product(product_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{product_id}", status_code=204, summary="Delete product")
async def delete_product(
    product_id: int, service: AdminProductService = Depends(get_service)
):
    try:
        await service.delete_product(product_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

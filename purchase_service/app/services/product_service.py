from sqlalchemy.ext.asyncio import AsyncSession

import httpx

from app.config import settings
from app.db.repository import ProductRepository
from app.schemas.product import (
    ProductResponse,
    PurchaseResponse,
    SearchProductResponse,
)


class ProductService:
    def __init__(self, session: AsyncSession):
        self.repo = ProductRepository(session)

    async def get_product_by_id(self, product_id: int) -> ProductResponse:
        product = await self.repo.get_by_id(product_id)
        if product is None:
            raise ValueError(f"Product with id={product_id} not found")
        return ProductResponse.model_validate(product)

    async def get_all_products(self, offset: int = 0, limit: int = 100) -> list[ProductResponse]:
        products = await self.repo.get_all(offset=offset, limit=limit)
        return [ProductResponse.model_validate(p) for p in products]

    async def purchase_product(self, product_id: int, quantity: int) -> PurchaseResponse:
        product = await self.repo.purchase(product_id, quantity)
        if product is None:
            raise ValueError(f"Product with id={product_id} not found")
        return PurchaseResponse(
            product_id=product.product_id,
            product_name=product.product_name,
            quantity_purchased=quantity,
            count_left=product.count_left,
            message=f"Successfully purchased {quantity} unit(s) of '{product.product_name}'",
        )

    async def search_products(self, query: str) -> list[SearchProductResponse]:
        url = f"{settings.search_service_url}/search/products"
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = client.get(url, params={"query": query})
            response = await response
            response.raise_for_status()
        return [SearchProductResponse(**item) for item in response.json()]

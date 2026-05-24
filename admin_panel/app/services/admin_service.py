from sqlalchemy.ext.asyncio import AsyncSession

from app.db.repository import ProductRepository
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate


class AdminProductService:
    def __init__(self, session: AsyncSession):
        self.repo = ProductRepository(session)

    async def list_products(self) -> list[ProductResponse]:
        products = await self.repo.get_all()
        return [ProductResponse.model_validate(p) for p in products]

    async def get_product(self, product_id: int) -> ProductResponse:
        product = await self.repo.get_by_id(product_id)
        if product is None:
            raise ValueError(f"Product {product_id} not found")
        return ProductResponse.model_validate(product)

    async def create_product(self, data: ProductCreate) -> ProductResponse:
        product = await self.repo.create(data)
        return ProductResponse.model_validate(product)

    async def update_product(self, product_id: int, data: ProductUpdate) -> ProductResponse:
        product = await self.repo.update(product_id, data)
        if product is None:
            raise ValueError(f"Product {product_id} not found")
        return ProductResponse.model_validate(product)

    async def delete_product(self, product_id: int) -> None:
        deleted = await self.repo.delete(product_id)
        if not deleted:
            raise ValueError(f"Product {product_id} not found")

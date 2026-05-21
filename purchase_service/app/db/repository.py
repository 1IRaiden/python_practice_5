from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product import Product


class ProductRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, product_id: int) -> Product | None:
        result = await self.session.execute(
            select(Product).where(Product.product_id == product_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self, offset: int = 0, limit: int = 100) -> list[Product]:
        result = await self.session.execute(
            select(Product).offset(offset).limit(limit)
        )
        return list(result.scalars().all())

    async def purchase(self, product_id: int, quantity: int) -> Product | None:
        product = await self.get_by_id(product_id)
        if product is None:
            return None
        if product.count_left < quantity:
            raise ValueError(
                f"Not enough stock. Requested: {quantity}, available: {product.count_left}"
            )
        await self.session.execute(
            update(Product)
            .where(Product.product_id == product_id)
            .values(count_left=Product.count_left - quantity)
        )
        await self.session.commit()
        await self.session.refresh(product)
        return product

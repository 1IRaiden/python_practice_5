from elasticsearch import AsyncElasticsearch

from app.db.repository import ProductSearchRepository
from app.schemas.product import ProductDocument, ProductSearchResponse


class SearchService:
    def __init__(self, es: AsyncElasticsearch):
        self.repo = ProductSearchRepository(es)

    async def search_products(self, query: str) -> list[ProductSearchResponse]:
        return await self.repo.search(query)

    async def save_product(self, product: ProductDocument) -> None:
        await self.repo.save(product)

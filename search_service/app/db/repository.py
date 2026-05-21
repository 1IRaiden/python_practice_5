from elasticsearch import AsyncElasticsearch

from app.config import settings
from app.schemas.product import ProductDocument, ProductSearchResponse


class ProductSearchRepository:
    def __init__(self, es: AsyncElasticsearch):
        self.es = es
        self.index = settings.elasticsearch_index

    async def save(self, product: ProductDocument) -> None:
        await self.es.index(
            index=self.index,
            id=str(product.product_id),
            document=product.model_dump(mode="json"),
        )

    async def search(self, query: str) -> list[ProductSearchResponse]:
        body = {
            "query": {
                "multi_match": {
                    "query": query,
                    "fields": ["product_name^2", "product_description"],
                    "fuzziness": "AUTO",
                }
            }
        }
        response = await self.es.search(index=self.index, body=body)
        hits = response["hits"]["hits"]
        return [ProductSearchResponse(**hit["_source"]) for hit in hits]

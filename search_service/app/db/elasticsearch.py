from elasticsearch import AsyncElasticsearch

from app.config import settings

es_client = AsyncElasticsearch(hosts=[settings.elasticsearch_url])

PRODUCTS_INDEX_MAPPING = {
    "mappings": {
        "properties": {
            "product_id": {"type": "integer"},
            "product_name": {"type": "text", "analyzer": "standard"},
            "product_description": {"type": "text", "analyzer": "standard"},
            "create_time": {"type": "date"},
            "update_time": {"type": "date"},
        }
    }
}


async def ensure_index():
    exists = await es_client.indices.exists(index=settings.elasticsearch_index)
    if not exists:
        await es_client.indices.create(
            index=settings.elasticsearch_index,
            body=PRODUCTS_INDEX_MAPPING,
        )


async def get_es() -> AsyncElasticsearch:
    return es_client

import asyncio
import logging
from datetime import datetime, timezone

from elasticsearch import AsyncElasticsearch
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from config import settings

logging.basicConfig(level=logging.INFO, format="%(asctime)s [ETL] %(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

engine = create_async_engine(settings.database_url, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

es = AsyncElasticsearch(hosts=[settings.elasticsearch_url])

# State: track the last sync time so we only pull updated rows
_last_sync_time: datetime | None = None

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
    exists = await es.indices.exists(index=settings.elasticsearch_index)
    if not exists:
        await es.indices.create(index=settings.elasticsearch_index, body=PRODUCTS_INDEX_MAPPING)
        logger.info("Created Elasticsearch index '%s'", settings.elasticsearch_index)


async def extract(session: AsyncSession, since: datetime | None) -> list[dict]:
    if since is None:
        query = text("SELECT product_id, product_name, product_description, create_time, update_time FROM products")
        result = await session.execute(query)
    else:
        query = text(
            "SELECT product_id, product_name, product_description, create_time, update_time "
            "FROM products WHERE update_time > :since"
        )
        result = await session.execute(query, {"since": since})
    rows = result.mappings().all()
    return [dict(row) for row in rows]


async def load(records: list[dict]) -> int:
    if not records:
        return 0
    loaded = 0
    for record in records:
        doc = {
            "product_id": record["product_id"],
            "product_name": record["product_name"],
            "product_description": record["product_description"],
            "create_time": record["create_time"].isoformat() if record["create_time"] else None,
            "update_time": record["update_time"].isoformat() if record["update_time"] else None,
        }
        await es.index(
            index=settings.elasticsearch_index,
            id=str(record["product_id"]),
            document=doc,
        )
        loaded += 1
    return loaded


async def run_etl():
    global _last_sync_time
    logger.info("Starting ETL run (since=%s)", _last_sync_time)
    sync_start = datetime.now(timezone.utc)
    try:
        async with AsyncSessionLocal() as session:
            records = await extract(session, _last_sync_time)
        logger.info("Extracted %d record(s) from PostgreSQL", len(records))
        loaded = await load(records)
        logger.info("Loaded %d record(s) into Elasticsearch", loaded)
        _last_sync_time = sync_start
    except Exception as exc:
        logger.error("ETL error: %s", exc, exc_info=True)


async def main():
    logger.info("ETL service starting. Interval: %ds", settings.etl_interval_seconds)
    await ensure_index()
    while True:
        await run_etl()
        await asyncio.sleep(settings.etl_interval_seconds)


if __name__ == "__main__":
    asyncio.run(main())

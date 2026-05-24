from datetime import datetime

from pydantic import BaseModel


class ProductDocument(BaseModel):
    product_id: int
    product_name: str
    product_description: str | None = None
    create_time: datetime | None = None
    update_time: datetime | None = None


class ProductSearchResponse(BaseModel):
    product_id: int
    product_name: str
    product_description: str | None = None
    create_time: datetime | None = None
    update_time: datetime | None = None

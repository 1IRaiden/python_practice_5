from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    product_name: str
    product_description: str | None = None
    count_left: int = 0


class ProductResponse(ProductBase):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    create_time: datetime
    update_time: datetime


class PurchaseRequest(BaseModel):
    quantity: int = 1


class PurchaseResponse(BaseModel):
    product_id: int
    product_name: str
    quantity_purchased: int
    count_left: int
    message: str


class SearchProductResponse(BaseModel):
    product_id: int
    product_name: str
    product_description: str | None = None
    create_time: datetime | None = None
    update_time: datetime | None = None

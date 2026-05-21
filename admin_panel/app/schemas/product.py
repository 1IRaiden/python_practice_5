from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProductCreate(BaseModel):
    product_name: str
    product_description: str | None = None
    count_left: int = 0


class ProductUpdate(BaseModel):
    product_name: str | None = None
    product_description: str | None = None
    count_left: int | None = None


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    product_name: str
    product_description: str | None = None
    count_left: int
    create_time: datetime
    update_time: datetime

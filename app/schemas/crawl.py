from pydantic import BaseModel, HttpUrl, Field


class CrawlRequest(BaseModel):
    url: HttpUrl = Field(
        ...,
        description="Стартовый адрес страницы"
    )
    depth: int = Field(
        1,
        ge=0,
        le=5,
        description="Максимальная глубина обхода"
    )
    concurrency: int = Field(
        5,
        ge=1,
        le=20,
        description="Максимальное количество одновременно загружаемых страниц"
    )

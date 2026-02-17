from fastapi import Query
from pydantic import BaseModel

class PaginationParams(BaseModel):
    limit: int
    offset: int

async def pagination_params(
    limit: int = Query(
        50,
        ge=1,
        le=200,
        description="Максимальное количество страниц на страницу",
    ),
    offset: int = Query(
        0,
        ge=0,
        description="Смещение для пагинации",
    )
) -> PaginationParams:
    return PaginationParams(limit=limit, offset=offset)

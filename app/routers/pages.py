from fastapi import APIRouter, HTTPException, Query, Depends

from app.repositories import PageRepository
from app.schemas import PageContent, PageShort
from app.dependencies import PaginationParams, pagination_params

router = APIRouter(
    prefix="/pages",
    tags=["pages"],
)
repo = PageRepository()


@router.get(
    "/",
    summary="Список страниц в виде их адресов и заголовков с возможностью поиска по обоим полям",
)
async def list_pages(
        substring: str | None = Query(default=None),
        pagination: PaginationParams = Depends(pagination_params),
) -> list[PageShort]:
    rows = await repo.get_all_by_filter(
        substring,
        limit=pagination.limit,
        offset=pagination.offset,
    )
    return [
        PageShort(
            url=r[0],
            title=r[1],
        )
        for r in rows
    ]

@router.get(
    "/content",
    response_model=PageContent,
    summary="Тело конкретной страницы по её адресу",
)
async def get_page(url: str):
    page = await repo.get_by_url(url)

    if not page:
        raise HTTPException(
            status_code=404,
            detail="Page not found",
        )

    return PageContent(html=page.html)
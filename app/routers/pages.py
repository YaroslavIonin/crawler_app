from fastapi import APIRouter, HTTPException, Query

from app.repositories import PageRepository
from app.schemas import PageContent, PageShort

router = APIRouter(
    prefix="/pages",
    tags=["pages"],
)
repo = PageRepository()


@router.get("/")
async def list_pages(
        substring: str | None = Query(default=None)
) -> list[PageShort]:
    rows = await repo.get_all_by_filter(substring)
    return [
        PageShort(
            url=r[0],
            title=r[1],
        )
        for r in rows
    ]

@router.get("/content", response_model=PageContent)
async def get_page(url: str):
    page = await repo.get_by_url(url)

    if not page:
        raise HTTPException(
            status_code=404,
            detail="Page not found",
        )

    return PageContent(html=page.html)
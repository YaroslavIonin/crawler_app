from fastapi import APIRouter, HTTPException

from app.repositories import PageRepository
from app.schemas import PageContent

router = APIRouter(
    prefix="/pages",
    tags=["pages"],
)
repo = PageRepository()


@router.get("/")
async def list_pages():
    rows = await repo.get_all()
    return [
        {
            "url": r[0],
            "title": r[1],
        }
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
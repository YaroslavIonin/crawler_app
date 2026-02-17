from fastapi import APIRouter, Query

from app.repositories import PageRepository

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

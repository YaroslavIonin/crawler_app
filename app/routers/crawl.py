from fastapi import APIRouter, HTTPException

from app.crawler import Crawler
from app.repositories import PageRepository
from app.schemas import CrawlRequest

router = APIRouter(
    prefix="/crawl",
    tags=["crawl"],
)
repo = PageRepository()


@router.post("/", summary="Запуск сбора данных произвольных страниц в интернете")
async def start_crawl(request: CrawlRequest):
    url = str(request.url)
    crawler = Crawler(request.concurrency, repo)

    try:
        await crawler.bfs_crawl(url, request.depth)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Crawl failed: {e}",
        )

    return {"status": "completed"}
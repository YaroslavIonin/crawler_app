from fastapi import APIRouter

from .pages import router as page_router
from .crawl import router as crawl_router

api_router = APIRouter(
    prefix="/api/v1",
)

api_router.include_router(page_router)
api_router.include_router(crawl_router)

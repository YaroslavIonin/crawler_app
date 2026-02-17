from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.models import Page
from app.db import async_session


class PageRepository:
    async def save(self, url: str, title: str, html: str) -> None:
        async with async_session() as session:
            page = Page(url=url, title=title, html=html)
            session.add(page)
            try:
                await session.commit()
            except IntegrityError:
                await session.rollback()

    async def get_by_url(self, url: str) -> Optional[Page]:
        async with async_session() as session:
            return await session.get(Page, url)

    async def get_all_by_filter(
            self,
            filter_substring: Optional[str] = None,
            limit: int = 50,
            offset: int = 0,
    ) -> List[tuple[str, str]]:
        async with async_session() as session:
            query = select(Page.url, Page.title)

            if filter_substring:
                query = query.where(
                    Page.title.ilike(f"%{filter_substring}%") |
                    Page.url.ilike(f"%{filter_substring}%")
                )

            query = query.limit(limit).offset(offset)

            result = await session.execute(query)
            return result.all()

import httpx
import asyncio
from typing import Set
from collections import deque

from app.utils import parse_html
from app.repositories import PageRepository


class Crawler:
    def __init__(self, max_concurrency: int, repo: PageRepository):
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.visited: Set[str] = set()
        self.page_repo = repo

    async def fetch(self, client: httpx.AsyncClient, url: str):
        async with self.semaphore:
            try:
                resp = await client.get(url, timeout=10)
                resp.raise_for_status()
                return resp.text
            except Exception:
                return None

    async def bfs_crawl(self, start_url: str, max_depth: int):
        queue = deque([(start_url, 0)])
        self.visited.add(start_url)

        async with httpx.AsyncClient(follow_redirects=True) as client:
            while queue:
                url, depth = queue.popleft()

                html = await self.fetch(client, url)
                if not html:
                    continue

                title, links = parse_html(url, html)
                await self.page_repo.save(url, title, html)

                if depth >= max_depth:
                    continue

                for link in links:
                    if link not in self.visited:
                        self.visited.add(link)
                        queue.append((link, depth + 1))

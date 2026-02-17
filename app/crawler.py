import httpx
import asyncio
from typing import Set


class Crawler:
    def __init__(self, max_concurrency: int):
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.visited: Set[str] = set()

    async def fetch(self, client: httpx.AsyncClient, url: str):
        async with self.semaphore:
            try:
                resp = await client.get(url, timeout=10)
                resp.raise_for_status()
                return resp.text
            except Exception:
                return None

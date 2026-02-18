import asyncio
from contextlib import asynccontextmanager

from app.db import engine, Base


@asynccontextmanager
async def lifespan(app):
    for _ in range(10):
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            break
        except:
            await asyncio.sleep(2)
    yield

    await engine.dispose()

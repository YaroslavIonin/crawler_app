from fastapi import FastAPI

from app.lifespan import lifespan
from app.routers import api_router


app = FastAPI(
    title="Async Web Crawler",
    lifespan=lifespan,
)

@app.get('/health')
async def get_health():
    return "Ok"


app.include_router(api_router)

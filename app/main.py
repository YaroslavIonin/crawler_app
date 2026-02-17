from fastapi import FastAPI

from app.lifespan import lifespan

app = FastAPI(
    title="Async Web Crawler",
    lifespan=lifespan,
)

@app.get('/health')
async def get_health():
    return "Ok"

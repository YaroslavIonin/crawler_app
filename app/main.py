from fastapi import FastAPI

app = FastAPI(title="Async Web Crawler")

@app.get('/health')
async def get_health():
    return "Ok"
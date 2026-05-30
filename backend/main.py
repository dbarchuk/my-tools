from fastapi import FastAPI

from backend.config import settings
from backend.dependencies.startup import lifespan
from backend.middlewares.logging import RequestLoggingMiddleware

app = FastAPI(debug=settings.debug, lifespan=lifespan)
app.add_middleware(RequestLoggingMiddleware)


@app.get("/health")
def read_root():
    return {"Hello": "World"}

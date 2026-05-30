from fastapi import FastAPI
from backend.dependencies.startup import lifespan
from backend.config import settings

app = FastAPI(debug=settings.debug, lifespan=lifespan)


@app.get("/health")
def read_root():
    return {"Hello": "World"}

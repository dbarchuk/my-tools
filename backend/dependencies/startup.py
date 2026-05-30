from contextlib import asynccontextmanager
from fastapi import FastAPI
from backend.database.manager import DatabaseManager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting FastAPI")
    database_manager = DatabaseManager()
    await database_manager.healthcheck()
    yield
    # Clean up the ML models and release the resources
    print("Shutdown FastAPI")
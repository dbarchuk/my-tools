from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.database.manager import DatabaseManager
from backend.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting FastAPI")
    database_manager = DatabaseManager()
    await database_manager.healthcheck()
    yield
    logger.info("Shutdown FastAPI")

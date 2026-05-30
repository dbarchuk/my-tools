from backend.config import settings
from backend.database.manager import DatabaseManager


db = DatabaseManager(
    database_url=settings.database_url,
    echo=settings.debug,
)

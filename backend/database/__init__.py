from backend.config import settings
from backend.database.manager import DatabaseManager

db = DatabaseManager(
    echo=settings.sql_echo,
)

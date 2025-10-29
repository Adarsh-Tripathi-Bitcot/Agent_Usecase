"""Configure Loguru for structured logging with metadata."""
from loguru import logger
import sys
from pathlib import Path
from config.config import settings


# Remove default logger
logger.remove()

# Configure console logging based on environment
if settings.log_format == "colored":
    format_string = (
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    )
else:
    format_string = (
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level} | "
        "{name}:{function}:{line} | "
        "{message}"
    )

# Add console handler
logger.add(
    sys.stdout,
    format=format_string,
    level=settings.log_level,
    colorize=True if settings.log_format == "colored" else False
)

# Add file handler for app logs
log_path = Path("logs/app.log")
log_path.parent.mkdir(exist_ok=True)

logger.add(
    "logs/app.log",
    level=settings.log_level,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} | {extra} | {message}",
    rotation="1 day",
    retention="30 days",
    compression="zip",
    serialize=False if settings.log_format == "colored" else True
)

logger.info("Logger configured successfully")



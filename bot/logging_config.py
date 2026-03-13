import sys
from loguru import logger

def setup_logger():
    """Configure the loguru logger with console and file sinks."""
    # Remove the default logger
    logger.remove()

    # Console Sink: User-friendly, INFO level, colorized
    logger.add(
        sys.stderr,
        level="INFO",
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
        colorize=True,
        enqueue=True,
    )

    # File Sink: Detailed, DEBUG level, rotational
    logger.add(
        "trading_bot.log",
        level="DEBUG",
        format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {name}:{module}:{line} - {message}",
        rotation="1 MB",
        enqueue=True,
    )

    logger.debug("Logger configuration initialized.")

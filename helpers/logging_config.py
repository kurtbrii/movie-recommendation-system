from loguru import logger
import sys


def configure_logging():
    logger.remove()

    # Custom level colors
    logger.level("DEBUG", color="<fg #FFA500>")  # orange
    logger.level("INFO", color="<white>")  # white
    logger.level("WARNING", color="<yellow>")  # yellow
    logger.level("ERROR", color="<red>")  # red
    logger.level("CRITICAL", color="<bold red>")

    logger.add(
        sys.stdout,
        colorize=True,
        level="DEBUG",
        enqueue=True,
        format="<white>{time:YYYY-MM-DD HH:mm:ss}</white> | "
        "<level>{level: <8}</level> | "
        "<level>{message}</level>",
    )


# Configure immediately on import so other modules can just do:
# `from helpers.logging_config import logger` and start logging.
configure_logging()

# Explicitly export the configured logger
__all__ = ["logger", "configure_logging"]

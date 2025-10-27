import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

def setup_logging() -> None:
    logs_dir = Path("logs")
    logs_dir.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # Console
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch_formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)s %(name)s - %(message)s"
    )
    ch.setFormatter(ch_formatter)

    # File (rotating)
    fh = RotatingFileHandler(logs_dir / "app.log", maxBytes=1_000_000, backupCount=3)
    fh.setLevel(logging.INFO)
    fh.setFormatter(ch_formatter)

    # Avoid duplicate handlers when reloading
    if not logger.handlers:
        logger.addHandler(ch)
        logger.addHandler(fh)
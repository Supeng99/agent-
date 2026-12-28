import sys
from loguru import logger
from pathlib import Path
from agent.src.core.config import get_settings

def setup_logger() -> None:
    settings = get_settings()
    logger.remove()

    logger.add(
        sys.stdout,
        level=settings.LOG_LEVEL,
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
            "<level>{message}</level>"
                   ),
                   colorize=True,
    )

    # 文件
    log_dir = Path(settings.LOG_DIR)
    log_dir.mkdir(parents=True, exist_ok=True)
    logger.add(
       str(log_dir / "{time:YYYY-MM-DD}.log"),
       level=settings.LOG_LEVEL,
       format="{time:YYYY-MM-DD HH:mm:ss} {level: <8} {name} {function} {line} {message}",
       rotation="00:00",
       retention="1 week",
       compression="gz",
       encoding="utf-8",
    )
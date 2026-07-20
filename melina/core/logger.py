"""
MelinaAI v4 Logger
"""

from __future__ import annotations

import logging
from pathlib import Path

from rich.console import Console
from rich.logging import RichHandler

from melina.config.settings import settings


class Logger:
    """
    Global Logger
    """

    _instance = None

    def __new__(cls):

        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self):

        if hasattr(self, "_initialized"):
            return

        self.console = Console()

        settings.LOG_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        logfile = Path(settings.LOG_DIR) / "melina.log"

        self.logger = logging.getLogger("Melina")

        self.logger.setLevel(settings.LOG_LEVEL)

        formatter = logging.Formatter(
            "[%(asctime)s] %(levelname)s : %(message)s"
        )

        rich_handler = RichHandler(
            rich_tracebacks=True,
            show_time=False
        )

        rich_handler.setFormatter(formatter)

        file_handler = logging.FileHandler(
            logfile,
            encoding="utf-8"
        )

        file_handler.setFormatter(formatter)

        if not self.logger.handlers:

            self.logger.addHandler(rich_handler)
            self.logger.addHandler(file_handler)

        self._initialized = True

    def info(self, message: str):

        self.logger.info(message)

    def warning(self, message: str):

        self.logger.warning(message)

    def error(self, message: str):

        self.logger.error(message)

    def debug(self, message: str):

        self.logger.debug(message)

    def critical(self, message: str):

        self.logger.critical(message)


logger = Logger()
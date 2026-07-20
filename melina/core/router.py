"""
MelinaAI Router
"""

from __future__ import annotations

from typing import Callable

from melina.core.logger import logger


class Router:

    def __init__(self):

        self._routes: dict[str, Callable] = {}

    def register(
        self,
        command: str,
        handler: Callable
    ) -> None:

        command = command.lower().strip()

        self._routes[command] = handler

        logger.info(f"Route eklendi : {command}")

    def exists(
        self,
        command: str
    ) -> bool:

        return command.lower().strip() in self._routes

    def dispatch(
        self,
        command: str,
        *args,
        **kwargs
    ):

        command = command.lower().strip()

        if command not in self._routes:

            logger.warning(f"Route bulunamadı : {command}")

            return None

        logger.info(f"Route çalıştırılıyor : {command}")

        return self._routes[command](
            *args,
            **kwargs
        )

    @property
    def routes(self):

        return self._routes


router = Router()
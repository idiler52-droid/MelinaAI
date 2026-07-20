"""
MelinaAI Lifecycle Manager
"""

from __future__ import annotations

from melina.core.logger import logger


class Lifecycle:

    def __init__(self):

        self._started = False

    @property
    def started(self):

        return self._started

    def startup(self):

        if self._started:
            logger.warning("Melina zaten çalışıyor.")
            return

        logger.info("Melina başlatılıyor...")

        self._started = True

        logger.info("Melina hazır.")

    def shutdown(self):

        if not self._started:
            logger.warning("Melina zaten kapalı.")
            return

        logger.info("Melina kapatılıyor...")

        self._started = False

        logger.info("Melina durduruldu.")


lifecycle = Lifecycle()
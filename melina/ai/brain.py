"""
MelinaAI Brain
"""

from __future__ import annotations

from melina.ai.intent_engine import intent_engine
from melina.core.logger import logger
from melina.intents.recall_name import recall_name
from melina.intents.remember_name import remember_name
from melina.services.chat_service import chat


class Brain:

    def think(self, message: str) -> str:

        logger.info(f"Gelen mesaj: {message}")

        intent = intent_engine.detect(message)

        logger.info(f"Intent: {intent}")

        handlers = {
            "remember_name": lambda: remember_name.execute(message),
            "recall_name": lambda: recall_name.execute(),
            "identity": lambda: (
                "Ben MelinaAI'yım Patron. "
                "Size yardımcı olmak için geliştirildim."
            ),
            "chat": lambda: chat.ask(message),
        }

        handler = handlers.get(intent)

        if handler:
            return handler()

        return "Bu komutu henüz bilmiyorum Patron."


brain = Brain()
"""
MelinaAI Chat Service
"""

from __future__ import annotations

import requests

from melina.ai.prompt_builder import prompt_builder
from melina.config.settings import settings
from melina.core.logger import logger


class ChatService:

    def __init__(self):
        self.url = f"{settings.OLLAMA_URL}/api/generate"
        self.model = settings.CHAT_MODEL

    def ask(self, message: str) -> str:

        prompt = prompt_builder.build(message)

        logger.info("Prompt oluşturuldu.")

        try:

            response = requests.post(
                self.url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=120
            )

            response.raise_for_status()

            data = response.json()

            logger.info("Ollama cevap verdi.")

            return data.get("response", "").strip()

        except Exception as ex:

            logger.error(str(ex))

            return f"Hata: {ex}"


chat = ChatService()
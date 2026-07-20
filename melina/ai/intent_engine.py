"""
MelinaAI Intent Engine
"""

from __future__ import annotations

import re


class IntentEngine:

    def _normalize(self, text: str) -> str:
        text = text.strip().lower()

        # Fazla boşlukları temizle
        text = re.sub(r"\s+", " ", text)

        # Noktalama işaretlerini kaldır
        text = re.sub(r"[?!.,;:]+$", "", text)

        return text

    def detect(self, message: str) -> str:

        text = self._normalize(message)

        # ----------------------------
        # Adımı sor
        # ----------------------------

        if text in (
            "benim adım ne",
            "adım ne",
        ):
            return "recall_name"

        # ----------------------------
        # Adımı kaydet
        # ----------------------------

        if text.startswith("benim adım "):

            kalan = text.replace("benim adım ", "", 1).strip()

            # "ne" ise kayıt değil
            if kalan == "ne":
                return "recall_name"

            if kalan:
                return "remember_name"

        # ----------------------------
        # Kimlik
        # ----------------------------

        if text == "sen kimsin":
            return "identity"

        # ----------------------------
        # Varsayılan
        # ----------------------------

        return "chat"


intent_engine = IntentEngine()
"""
Date Time Intent
"""

from __future__ import annotations

from datetime import datetime


class DateTimeIntent:

    def execute(
        self,
        message: str
    ) -> str:

        text = message.lower()

        if "saat" in text:

            return (
                f"Şu an saat "
                f"{datetime.now().strftime('%H:%M:%S')} Patron."
            )

        if "tarih" in text:

            return (
                f"Bugünün tarihi "
                f"{datetime.now().strftime('%d.%m.%Y')} Patron."
            )

        if "gün" in text:

            gunler = [
                "Pazartesi",
                "Salı",
                "Çarşamba",
                "Perşembe",
                "Cuma",
                "Cumartesi",
                "Pazar",
            ]

            return (
                f"Bugün "
                f"{gunler[datetime.now().weekday()]} Patron."
            )

        return "Tarih bilgisi alınamadı."


datetime_intent = DateTimeIntent()
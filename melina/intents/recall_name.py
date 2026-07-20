"""
Recall Name Intent
"""

from melina.memory.memory_service import memory


class RecallNameIntent:

    def execute(self) -> str:

        name = memory.recall("isim")

        if name:

            return f"Adınız {name} Patron."

        return "Henüz adınızı bilmiyorum Patron."


recall_name = RecallNameIntent()
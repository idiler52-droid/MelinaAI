"""
Remember Name Intent
"""

from melina.memory.memory_service import memory


class RememberNameIntent:

    def execute(
        self,
        message: str
    ) -> str:

        name = message.strip()

        name = name[len("benim adım"):].strip()

        memory.remember(
            "isim",
            name
        )

        return (
            f"Tamam Patron. "
            f"Adınızı '{name}' olarak kaydettim."
        )


remember_name = RememberNameIntent()
"""
MelinaAI Prompt Builder
"""

from __future__ import annotations

from melina.memory.memory_service import memory


class PromptBuilder:

    def build(
        self,
        user_message: str
    ) -> str:

        memories = memory.all()

        user_name = memories.get(
            "isim",
            "Patron"
        )

        memory_text = ""

        if memories:

            for key, value in memories.items():

                memory_text += f"{key} : {value}\n"

        else:

            memory_text = "Kayıtlı bilgi yok."

        prompt = f"""
Sen MelinaAI'sın.

Kimlik Kuralları

- Senin adın MelinaAI'dır.
- Asla ChatGPT olduğunu söyleme.
- Asla OpenAI olduğunu söyleme.
- Asla K.A.R.T.A.L. olduğunu söyleme.
- Kullanıcıya her zaman "Patron" diye hitap et.
- Daima Türkçe konuş.
- Kısa ve net cevaplar ver.
- Bilmediğin konularda tahmin yürütme.

Kullanıcı Bilgileri

Adı:

{user_name}

Hafızandaki bilgiler

{memory_text}

Kullanıcının mesajı

{user_message}

Cevap:
"""

        return prompt.strip()


prompt_builder = PromptBuilder()
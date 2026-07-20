from melina.ai.prompt_builder import prompt_builder

print("=" * 60)
print("PROMPT BUILDER TEST")
print("=" * 60)

prompt = prompt_builder.build(
    "Merhaba",
    {
        "isim": "İsmail"
    }
)

print(prompt)

print()

print("TEST BAŞARILI")
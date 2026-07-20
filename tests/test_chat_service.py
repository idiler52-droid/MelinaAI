from melina.services.chat_service import chat
from melina.memory.memory_service import memory

print("=" * 60)
print("CHAT SERVICE TEST")
print("=" * 60)

memory.remember(
    "isim",
    "ismail"
)

while True:

    message = input("\nPatron > ")

    if message.lower() in (
        "exit",
        "quit"
    ):
        break

    answer = chat.ask(message)

    print()

    print("Melina >", answer)
from melina.ai.intent_engine import intent_engine

print("=" * 60)
print("INTENT ENGINE TEST")
print("=" * 60)

while True:

    text = input("\nPatron > ")

    if text.lower() in (
        "exit",
        "quit"
    ):
        break

    print()

    print(intent_engine.detect(text))
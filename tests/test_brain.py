from melina.ai.brain import brain

print("=" * 60)
print("BRAIN TEST")
print("=" * 60)

while True:

    message = input("\nPatron > ")

    if message.lower() in (

        "exit",

        "quit"

    ):

        break

    print()

    print(

        "Melina >",

        brain.think(message)

    )
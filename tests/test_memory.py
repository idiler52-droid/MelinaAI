from melina.memory.memory_service import memory

print("=" * 60)
print("MEMORY TEST")
print("=" * 60)

memory.clear()

memory.remember(

    "isim",

    "İsmail"

)

memory.remember(

    "şehir",

    "Denizli"

)

print()

print(memory.recall("isim"))

print(memory.recall("şehir"))

print()

print(memory.all())

print()

memory.forget("şehir")

print(memory.all())

print()

print("MEMORY TEST BAŞARILI")